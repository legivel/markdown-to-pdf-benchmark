#!/usr/bin/env python3
"""Load, idle and quiet-machine phases, in their own file so run_local.py's timed batches stay as they are.
The protocol was written before any measurement with it (CHANGELOG.md, run 8).

Phases:
  quiet  print the quiet-machine check (tools/quiet.py) and exit 0 when it passes.
  load   documents per minute, latency and failures with 1, 4 and 8 documents at once, every target below, on the speed
         document. Per (target, level): K = level warm-up requests (discarded), then requests handed to `level`
         workers, each sending its next request as soon as the last returns (closed loop). Every request is a new
         process (curl for a service, convert.sh for a command-line tool), timed in this script from start to exit.
         docs/min = M / (last end - first start) * 60. A request fails on a non-zero exit (curl --fail: any non-2xx);
         failures are counted per level; a level with any failure gets no rate and no times, only its count. Then,
         untimed, the same level runs again with the memory sampler (tools/proc_tree.py) for peak memory, because the
         sampler's ps calls slow the run.
  idle   service CPU and memory at rest: each service started and sampled 2 s, 3 times, no request (Chrome), or
         sampled for 10 s (legivel, an external process); the CPU baseline for the load rows.

Targets:
  legivel/default            the server on this computer (LEGIVEL_API_URL, localhost only, as run_local.py). Every
                             request has its own body with a fresh nonce, built before timing, so no cache answers it.
                             CPU: the listening process's CPU seconds before and after (run_local.server_cpu_s), per
                             document. Memory: the listening process's tree.
  chrome-print/<cfg>-concurrent   the Chrome print service, warm browser, a new tab per request, not queued
                             (chrome-print-server.mjs concurrent); started fresh per level. CPU (memory pass): the
                             ps-sum over the server's tree (tools/proc_tree.py; wait4 loses Chrome's helpers), minus
                             the idle phase's median start CPU, per document (warm-ups counted). Memory: its tree.
  chrome-print/best-effort-warm-page   one tab, serial by design: labelled «serial» in every table.
  <cli tool>/<cfg>           the command-line routes of run_local.CLI. CPU: wait4 per request. Memory: the tree of
                             this script during the memory pass, so with 8 at once it is 8 processes' memory together.

Quiet-machine guard (tools/quiet.py): before the phase, wait up to QUIET_WAIT_S for the 1-minute load average to
fall to LOAD_MAX or below with none of our build jobs running; before every (target, level), no build job (load
logged). LOAD_MAX is a parameter, logged with every batch.

Usage: run_extra.py <results-dir> <outputs-dir> --phase load|idle|quiet [--only SUBSTR] [--skip A,B] [--levels 1,4,8]
       [--requests 40] [--seed N] [--dry]
--duration S: each level runs S seconds after its warm-ups (the published run: 60 s timed, 20 s memory pass).
--trial: the full protocol on a machine that is not quiet: guard logged, not enforced, every record has
"trial": true. Never a published result.
--dry: level 1 and 2 requests unless --levels / --requests say otherwise, no memory pass, quiet guard reported but
not enforced; its own folders. Never mixed with timed results.
"""
import argparse
import csv
import json
import os
import random
import shutil
import statistics
import subprocess
import sys
import tempfile
import threading
import time
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "tools"))
import run_local as rl  # noqa: E402
import proc_tree  # noqa: E402
import quiet  # noqa: E402

ROOT = rl.ROOT
SPEED_DOC = "candidates/common-nofootnotes"  # the timed speed document
TARGETS = ["legivel/default", "chrome-print/default-concurrent", "chrome-print/best-effort-concurrent",
           "chrome-print/best-effort-warm-page"] + rl.CLI
SERIAL = {"chrome-print/best-effort-warm-page"}
TRIAL = False


def is_service(tc):
    return tc.split("/")[1].endswith(("-concurrent", "-warm-page"))


def chrome_server(cfg, port):
    base = cfg.removesuffix("-concurrent").removesuffix("-warm-page")
    mode = ["concurrent"] if cfg.endswith("-concurrent") else ["warm-page"]
    srv = subprocess.Popen(["node", "bench/chrome-print-server.mjs", base, str(port)] + mode, stdout=subprocess.PIPE,
                           text=True, cwd=ROOT)
    if srv.stdout.readline().strip() != f"ready {port}":
        srv.kill()
        raise RuntimeError(f"chrome server {cfg} did not start")
    return srv


def stop_server(srv):
    srv.terminate()
    rc, cpu, maxrss = proc_tree.wait_rusage(srv)
    return cpu, maxrss


def write_body(src, path):
    """The default legivel request of tools/legivel-body.py (no option): Markdown + fresh nonce, page setup."""
    md = (ROOT / src).read_text(encoding="utf-8") + "\n<!-- bench-nonce: %s -->\n" % uuid.uuid4()
    Path(path).write_text(json.dumps({"markdown": md, "page": {"size": "A4", "margin": "20mm"}}))


def make_command(tc, i, tmp, legivel, port):
    """Shell command i for target tc, writing its own output; a legivel body is written here, before the command
    is started, so its time is never inside the request's time."""
    tool, cfg = tc.split("/")
    src = rl.source(tool, SPEED_DOC)
    out = Path(tmp) / "out"
    out.mkdir(exist_ok=True)
    pdf = out / f"{tool}-{cfg}-{i % 64}.pdf"  # outputs reused in a ring: duration levels send thousands
    if tool == "legivel":
        body = Path(tmp) / f"body-{tool}-{i}.json"
        write_body(src, body)
        return legivel.cmd(pdf, body, Path(tmp) / f"hdr-{i % 64}.txt")
    if is_service(tc):
        return f"timeout 300 curl -sS --fail --max-time 300 -o {pdf} --data-binary @{src} http://127.0.0.1:{port}/render"
    return f"timeout 300 bench/convert.sh {tool} {cfg} {src} {pdf}"


def commands(tc, n, tmp, legivel, port):
    return [make_command(tc, i, tmp, legivel, port) for i in range(n)]


def drive_duration(make, level, seconds):
    """Closed loop for a fixed time: `level` workers each start a new request as soon as the last exits, until the
    deadline; a request started before the deadline completes and counts. make(i) builds request i (body written
    before its clock starts). Returns one record per request."""
    recs, lock, counter = [], threading.Lock(), [0]
    deadline = time.perf_counter() + seconds

    def worker(w):
        while time.perf_counter() < deadline:
            with lock:
                i = counter[0]
                counter[0] += 1
            c = make(i)
            t0 = time.perf_counter()
            p = subprocess.Popen(c, shell=True, cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
            rc, cpu, _ = proc_tree.wait_rusage(p)
            t1 = time.perf_counter()
            err = p.stderr.read().decode(errors="replace")[-300:]
            body = Path(c.split("--data-binary @")[1].split()[0]) if "body-legivel" in c else None
            if body:
                body.unlink(missing_ok=True)
            with lock:
                recs.append({"i": i, "worker": w, "start": t0, "end": t1, "latency_s": t1 - t0, "rc": rc,
                             "client_cpu_s": cpu, "stderr_tail": err.strip()})

    ts = [threading.Thread(target=worker, args=(w,)) for w in range(level)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    return sorted(recs, key=lambda r: r["i"])


def drive(cmds, level):
    """Closed loop: `level` workers take the next command when their last one exits. Returns one record per command."""
    recs, lock, it = [], threading.Lock(), iter(enumerate(cmds))

    def worker(w):
        while True:
            with lock:
                nxt = next(it, None)
            if nxt is None:
                return
            i, c = nxt
            t0 = time.perf_counter()
            p = subprocess.Popen(c, shell=True, cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
            rc, cpu, _ = proc_tree.wait_rusage(p)
            t1 = time.perf_counter()
            err = p.stderr.read().decode(errors="replace")[-300:]
            with lock:
                recs.append({"i": i, "worker": w, "start": t0, "end": t1, "latency_s": t1 - t0, "rc": rc,
                             "client_cpu_s": cpu, "stderr_tail": err.strip()})

    ts = [threading.Thread(target=worker, args=(w,)) for w in range(level)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    return sorted(recs, key=lambda r: r["i"])


def summarise(recs):
    ok = [r for r in recs if r["rc"] == 0]
    span = max(r["end"] for r in recs) - min(r["start"] for r in recs)
    if len(ok) < len(recs):  # a level with any failure gets no rate and no times (run_local.py's failed-batch rule)
        return {"requests": len(recs), "failed": len(recs) - len(ok), "span_s": round(span, 3), "docs_per_min": None,
                "median_s": None, "p90_s": None, "client_cpu_s_per_doc": None}
    lat = sorted(r["latency_s"] for r in ok)
    q = statistics.quantiles(lat, n=10) if len(lat) >= 2 else lat * 9
    return {"requests": len(recs), "failed": len(recs) - len(ok), "span_s": round(span, 3),
            "docs_per_min": round(len(ok) / span * 60, 1) if span else None,
            "median_s": round(statistics.median(lat), 3) if lat else None, "p90_s": round(q[8], 3) if lat else None,
            "client_cpu_s_per_doc": round(sum(r["client_cpu_s"] for r in ok) / len(ok), 3) if ok else None}


def level_run(res, tc, level, m, tmp, legivel, idle_cpu, memory, dry, seconds=None):
    tool, cfg = tc.split("/")
    name = f"load-{tool}-{cfg}-x{level}" + ("-memory" if memory else "")
    port = random.Random(name).randint(30000, 39999)
    q = quiet.wait_quiet(enforce=not (dry or TRIAL))
    rl.log(res, {"batch": name, "quiet": q, "trial": TRIAL})
    srv = chrome_server(cfg, port) if is_service(tc) else None
    cmds = commands(tc, level if seconds else level + m, tmp, legivel, port)
    root = srv.pid if srv else (quiet.listening_pid(legivel.url) if tool == "legivel" else os.getpid())
    sampler = proc_tree.Sampler(root).start() if memory and root else None
    c0 = rl.server_cpu_s(legivel.url) if tool == "legivel" else None
    before = rl.runner_snapshot()
    warm = drive(cmds[:level], level)
    if seconds:
        recs = drive_duration(lambda i: make_command(tc, level + i, tmp, legivel, port), level, seconds)
    else:
        recs = drive(cmds[level:], level)
    after = rl.runner_snapshot()
    rec = {"target": tc, "level": level, "serial": tc in SERIAL, "pass": "memory" if memory else "timed",
           "duration_s": seconds, "requests_fixed": None if seconds else m,
           "warmup_failed": sum(1 for r in warm if r["rc"]), **summarise(recs),
           "ci_activity": bool(before["busy_slots"] or after["busy_slots"] or after["jobs_started_total"] != before["jobs_started_total"]),
           "before": before["state"], "after": after["state"], "load_max": quiet.LOAD_MAX, "trial": TRIAL}
    if tool == "legivel":
        c1 = rl.server_cpu_s(legivel.url)
        if c0 is not None and c1 is not None:
            rec["service_cpu_s_per_doc"] = round((c1 - c0) / (level + len(recs)), 3)
    if srv:
        time.sleep(0.2)  # let the last tab's processes be sampled
    if sampler:
        rec.update({f"mem_{k}": v for k, v in sampler.stop().items()})
    if srv:
        _, maxrss = stop_server(srv)
        rec["service_max_single_rss_mb_exact"] = maxrss  # from wait4: the reaped processes only, a lower bound
        if memory and idle_cpu is not None:  # ps-sum method (tools/proc_tree.py), memory pass only
            rec["service_cpu_s_per_doc"] = round((rec["mem_tree_cpu_s_last_seen"] - idle_cpu) / (level + len(recs)), 3)
    if tool != "legivel" and not is_service(tc):
        rec["cpu_s_per_doc"] = rec["client_cpu_s_per_doc"]  # the CLI's own CPU, children included
    d = res / "load"
    d.mkdir(exist_ok=True)
    with open(d / f"{name}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(recs[0].keys()))
        w.writeheader()
        w.writerows(recs)
    with open(res / "load.jsonl", "a") as f:
        f.write(json.dumps(rec) + "\n")
    return rec


def idle(res, tmp, legivel, runs=3):
    """Chrome: start-stop CPU with no request (median of runs) and idle tree memory; legivel: 10 s of idle samples."""
    out = {}
    for cfg in ("default-concurrent", "best-effort-concurrent", "best-effort-warm-page"):
        cpus, mems = [], []
        for i in range(runs):
            srv = chrome_server(cfg, random.Random(f"idle{cfg}{i}").randint(40000, 49999))
            s = proc_tree.Sampler(srv.pid).start()
            time.sleep(2)
            r = s.stop()
            stop_server(srv)
            mems.append(r["peak_tree_rss_mb"])
            cpus.append(r["tree_cpu_s_last_seen"])  # start + 2 s idle, ps-sum method; stop not counted
        out[f"chrome-print/{cfg}"] = {"start_stop_cpu_s_median": round(statistics.median(cpus), 3), "start_stop_cpu_s": cpus,
                                      "idle_tree_rss_mb_median": statistics.median(mems)}
    if legivel:
        pid = quiet.listening_pid(legivel.url)
        if pid:
            s = proc_tree.Sampler(pid).start()
            c0 = rl.server_cpu_s(legivel.url)
            time.sleep(10)
            out["legivel/default"] = dict(s.stop(), idle_cpu_s_per_10s=round(rl.server_cpu_s(legivel.url) - c0, 3))
    (res / "idle.json").write_text(json.dumps(out, indent=1))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results")
    ap.add_argument("outputs")
    ap.add_argument("--phase", required=True, choices=["load", "idle", "quiet"])
    ap.add_argument("--only", default="")
    ap.add_argument("--skip", default="", help="comma-separated substrings; targets matching any are left out")
    ap.add_argument("--levels", default=None, help="default 1,4,8; with --dry default 1")
    ap.add_argument("--requests", type=int, default=None, help="default 40; with --dry default 2")
    ap.add_argument("--seed", type=int, default=202611108)
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--duration", type=float, default=None, help="seconds per level (timed pass)")
    ap.add_argument("--memory-duration", type=float, default=None, help="seconds per level, memory pass")
    ap.add_argument("--trial", action="store_true", help="full protocol, quiet guard logged but not enforced; every "
                    "record marked trial (a machine that is not quiet; never a published result)")
    a = ap.parse_args()
    global TRIAL
    TRIAL = a.trial
    if a.phase == "quiet":
        q = quiet.check()
        print(json.dumps(q))
        sys.exit(0 if q["quiet"] else 1)
    res = Path(a.results).resolve()
    res.mkdir(parents=True, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="md-extra-")
    skip = [x for x in a.skip.split(",") if x]
    targets = [t for t in TARGETS if a.only in t and not any(x in t for x in skip)]
    legivel = rl.Legivel(tmp) if "legivel/default" in targets else None
    levels = [int(x) for x in (a.levels or ("1" if a.dry else "1,4,8")).split(",")]
    m = a.requests or (2 if a.dry else 40)
    try:
        if a.phase == "idle":
            print(json.dumps(idle(res, tmp, legivel)))
            return
        idle_f = res / "idle.json"
        idle_cpu = json.loads(idle_f.read_text()) if idle_f.exists() else {}
        rl.log(res, {"phase": "session start", "trial": TRIAL, "quiet": quiet.wait_quiet(enforce=not (a.dry or TRIAL), load=True)})
        batches = [(t, lv) for t in targets for lv in levels]
        random.Random(a.seed).shuffle(batches)
        rl.log(res, {"phase": "load", "seed": a.seed, "requests": m, "order": [f"{t} x{lv}" for t, lv in batches],
                     "load_max": quiet.LOAD_MAX, "dry": a.dry})
        for t, lv in batches:
            ic = idle_cpu.get(t, {}).get("start_stop_cpu_s_median")
            print(json.dumps(level_run(res, t, lv, m, tmp, legivel, ic, False, a.dry, a.duration)), flush=True)
            if not a.dry:
                level_run(res, t, lv, m, tmp, legivel, ic, True, a.dry, a.memory_duration or a.duration)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
