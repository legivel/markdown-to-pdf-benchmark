#!/usr/bin/env python3
"""The timed run: every tool on one computer, timed the same way (hyperfine -N, wall clock), batches in random order.

Usage: run_local.py <results-dir> <outputs-dir> [--seed N] [--phase warm|cold|rss|a11y|all] [--only SUBSTR]
  warm: one batch per (tool config, document): 3 warm-ups + 20 runs, every document of corpus/.
  cold: command-line tools that start a process per run, full.md, 10 runs, every per-tool cache emptied before each
        run (no sudo, so the OS file cache and the CoreText font cache are not purged).
  rss:  one /usr/bin/time -l run per command-line config on full.md.
  a11y: the accessible variant (below).
Every timed command runs under `timeout 300`.

Rules, each fixed before the timed run it first applied to (CHANGELOG.md has the history):
- Quiet machine (tools/quiet.py): before the session's first batch, wait for the 1-minute load average to reach
  LOAD_MAX (default 2.0) with none of our build jobs running; before every batch attempt, check that no build job
  runs (the load is logged only). The run stops after QUIET_WAIT_S otherwise. Dry runs report it only.
- Error output per run: hyperfine --output=inherit, so every run's stdout and stderr land in the batch's .txt log, in
  run order (no extra process in the timed command).
- Failure rate: hyperfine -i, so every run of a batch completes and records its exit code. A batch fails when any run
  exits non-zero (timeouts included).
- Re-run rule: a failed batch is run once more in full. The failed attempt's .json and .txt move to
  hyperfine-failed/<name>-attempt<N>.*; both attempts are reported with their failure rates (runs failed / runs). A
  batch that fails twice stays failed and gets no times in the tables. A re-run because a build job started is
  separate: the state of the computer is logged before and after each batch, and a batch during which a build job ran
  is run again (at most twice more).
- Right-to-left variant: every document with the Arabic notice, for the best-effort configs and legivel. The Pandoc
  routes and legivel get Pandoc fenced divs (`::: {lang=ar dir=rtl}`, corpus/rtl-pandoc), legivel's own documented
  syntax too; the browser routes and md-to-pdf get the HTML div form (corpus/rtl-html).
- Static fonts: the best-effort-static-fonts configs (static Noto instances, bench/fonts-static) on the Arabic and
  Devanagari feature files and the right-to-left Arabic file.
- Cache test (legivel): cache-fixed-label against cache-fresh-nonce, a visible 8-digit label in every Mermaid diagram
  and formula, on every document that has either (tools/legivel-body.py).
- First document for legivel (LEGIVEL_COLD=1): `cold-legivel-default-full` starts the server in --prepare and times
  the first request; `cold-start-legivel-default-full` times «server start + ready + first request», each run on a
  fresh process. The second is the row comparable with the command-line cold runs, which include their process start.
  tools/legivel-cold.sh polls the server every LEGIVEL_COLD_POLL_S (default 0.01 s).
- Accessible variant (phase `a11y`, part of `all`): every tool's accessibility config on corpus/a11y (legivel, Chrome,
  md-to-pdf: Mermaid accTitle/accDescr) or corpus/a11y-pandoc (Pandoc routes: mermaid-filter caption), built by
  build_a11y_variant.py. Configs: A11Y_CONFIGS (Typst gets `best-effort-ua1`, best-effort plus --pdf-standard=ua-1).
  Each (config, document) is rendered once, untimed, into the outputs folder, for checks.py and veraPDF; the record is
  in <results>/a11y-untimed/. Typst UA-1 refuses documents that break PDF/UA-1, so it is then timed (warm, N = 20) on
  every document where the untimed run wrote a PDF, inside the warm shuffle. The other configs are timed on the plain
  corpus already. --a11y-corpus a11y-noformula switches to the variant without formulas (not used in the published
  run).
- --speed-doc common-nofootnotes: corpus/candidates/common-nofootnotes.md (common.md without its 11 footnotes) replaces
  common.md in every warm batch; the output is named <config>-common-nofootnotes.pdf. The published run uses it.
- Order: the accessible renders run first, untimed; the Typst UA-1 batches that wrote a PDF are then shuffled in with
  the warm batches, so they share the warm phase's random order and conditions. The timed run uses --phase all.
- --dry: one run per batch (no warm-ups), phases warm and a11y only: an untimed check that every route and document
  renders before the timed run. Never mixed with timed results: give it its own results and outputs folders.
- Server CPU: legivel's server CPU seconds are sampled around every legivel warm batch (ps on the listening process;
  legivel-server-cpu.csv), so the tables show CPU per request beside the command-line tools' own CPU.

Commands run from the folder root with relative paths.

legivel (a server on this computer, never the hosted service): needs LEGIVEL_API_URL (http://localhost or 127.0.0.1
only; the script refuses any other host) and LEGIVEL_API_KEY in the environment; LEGIVEL_API_HOST (optional) is sent
as the Host header; LEGIVEL_SPACING_S (optional, default 0) sleeps before each request. The key goes into a temporary
header file outside this folder (mode 600, removed at exit), so it never appears in a command line or a result file.
Each request carries a fresh nonce (tools/legivel-body.py, run by hyperfine --prepare), so no cache can answer it.
The legivel batches cannot be rerun outside legivel: the server is not published (README.md).
"""
import argparse
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "tools"))
import quiet  # noqa: E402  run 8: quiet-machine guard (tools/quiet.py)
ROOT = HERE.parent
CORPUS = ROOT / "corpus"
LOGS = Path(os.environ.get("BUILD_RUNNER_LOGS", Path.home() / ".local/share/build-runner/logs"))
CLI = ["pandoc-typst/default", "pandoc-typst/best-effort", "pandoc-weasyprint/default", "pandoc-weasyprint/best-effort",
       "md-to-pdf/default", "md-to-pdf/best-effort", "chrome-print/default", "chrome-print/best-effort"]
WARM_BROWSER = ["chrome-print/default-warm-browser", "chrome-print/best-effort-warm-browser", "chrome-print/best-effort-warm-page"]
SERVICE = ["legivel/default", "legivel/untagged"]
# Run 4: static Noto instances (bench/fonts-static) on the text-layer feature files and the RTL Arabic file.
STATIC = ["pandoc-typst/best-effort-static-fonts", "pandoc-weasyprint/best-effort-static-fonts",
          "md-to-pdf/best-effort-static-fonts", "chrome-print/best-effort-static-fonts"]
STATIC_DOCS = ["features/arabic", "features/devanagari", "rtl:features/arabic"]
# Run 4 cache test: every document with a Mermaid diagram or a formula; and the run 3's mermaid.md pair.
CACHE = ["legivel/cache-fixed-label", "legivel/cache-fresh-nonce"]
CACHE_DOCS = ["full", "full-part1", "full-part2", "full-part3", "features/mermaid", "features/math"]
PASS3_PAIR = []  # run 6: the run 3's mermaid.md pair is dropped
LEGIVEL_BODY_OPTS = {"default": "", "untagged": "--untagged ", "tagged": "--tagged ", "default-nonce-in-blocks": "--deep ",
                     "cache-fixed-label": "--cache fixed ", "cache-fresh-nonce": "--cache nonce "}
DOCS = ["full", "full-part1", "full-part2", "full-part3", "common"] + sorted(
    f"features/{p.stem}" for p in (CORPUS / "features").glob("*.md"))
# Right-to-left variant: every document with the Arabic notice, for the best-effort configs and legivel.
RTL_DOCS = ["rtl:full", "rtl:full-part3", "rtl:features/arabic"]
# Run 7: each tool's accessibility config on the accessible variant (module docstring).
A11Y_CONFIGS = ["pandoc-typst/best-effort-ua1", "pandoc-weasyprint/best-effort", "md-to-pdf/best-effort",
                "chrome-print/best-effort", "legivel/default"]
A11Y_DOCS = [f"a11y:{d}" for d in DOCS]
A11Y_CORPUS = "a11y"  # or "a11y-noformula" (--a11y-corpus)
DRY = False  # --dry: one run per batch, no warm-ups
RTL_CONFIGS = ["pandoc-typst/best-effort", "pandoc-weasyprint/best-effort", "md-to-pdf/best-effort", "chrome-print/best-effort",
               "chrome-print/best-effort-warm-browser", "chrome-print/best-effort-warm-page", "legivel/default", "legivel/untagged"]


def docname(doc):
    return doc.replace("rtl:", "rtl-").replace("a11y:", "a11y-").replace("features/", "feature-").replace("candidates/", "")


def source(tool, doc):
    """Relative path of the Markdown a tool gets: the plain corpus, or its RTL variant (Pandoc fenced div for the
    Pandoc routes and, from run 7, legivel; HTML div for the browser routes and md-to-pdf)."""
    if doc.startswith("a11y:"):
        pandoc = A11Y_CORPUS.replace("a11y", "a11y-pandoc", 1)
        return f"corpus/{pandoc if tool.startswith('pandoc-') else A11Y_CORPUS}/{doc[5:]}.md"
    if doc.startswith("rtl:"):
        variant = "rtl-pandoc" if tool.startswith("pandoc-") or tool == "legivel" else "rtl-html"
        return f"corpus/{variant}/{doc[4:]}.md"
    return f"corpus/{doc}.md"


def runner_snapshot():
    jobs, busy = 0, []
    for f in sorted(LOGS.glob("slot-*.log")):
        lines = [ln for ln in f.read_text(errors="replace").splitlines() if re.search(r"job waiting|job started|job finished", ln)]
        jobs += sum(1 for ln in lines if "job started" in ln)
        if lines and "job started" in lines[-1]:
            busy.append(f.stem)
    state = subprocess.run([str(HERE / "runner-state.sh")], capture_output=True, text=True).stdout.strip()
    return {"jobs_started_total": jobs, "busy_slots": busy, "state": state}


def log(res, rec):
    with open(res / "runner-log.jsonl", "a") as f:
        f.write(json.dumps(rec) + "\n")


def hyperfine(res, name, cmd, prepare=None, conclude=None, warmup=3, runs=20, env=None):
    if DRY:
        warmup, runs = 0, 1
    (res / "hyperfine").mkdir(parents=True, exist_ok=True)
    out = res / "hyperfine" / f"{name}.json"
    args = ["hyperfine", "-N", "--warmup", str(warmup), "--runs", str(runs), "--export-json", str(out), "--command-name", name,
            "--output=inherit",  # run 7: every run's stdout and stderr go to the .txt log below
            "-i"]  # run 7: every run completes and records its exit code, so a failed batch has a failure rate
    if prepare:
        args += ["--prepare", prepare]
    if conclude:
        args += ["--conclude", conclude]
    args.append(cmd)
    with open(res / "hyperfine" / f"{name}.txt", "w") as f:
        rc = subprocess.run(args, stdout=f, stderr=subprocess.STDOUT, env=env, cwd=ROOT).returncode
    if rc == 0:  # with -i hyperfine exits 0 on failed runs: the batch fails when any run's exit code is not 0
        ms = json.loads(out.read_text())["results"][0]["measurements"]
        rc = 1 if any(m.get("exit_code", 0) for m in ms) else 0
    return rc


def batch(res, name, fn):
    """Run fn() with the computer's state logged; re-run when a build job was active (at most twice more), and once more when the
    batch failed (re-run rule, module docstring); a failed attempt's files move to hyperfine-failed/."""
    failed_reruns = ci_reruns = 0
    for attempt in range(4):
        q = quiet.wait_quiet(enforce=not DRY)  # no build job running (load logged only); stops the run otherwise
        before = runner_snapshot()
        t0 = time.time()
        rc = fn()
        after = runner_snapshot()
        ci = bool(before["busy_slots"] or after["busy_slots"] or after["jobs_started_total"] != before["jobs_started_total"])
        log(res, {"batch": name, "attempt": attempt + 1, "rc": rc, "seconds": round(time.time() - t0, 1),
                  "before": before["state"], "after": after["state"], "ci_activity": ci, "quiet": q})
        if rc != 0 and failed_reruns == 0:
            failed_reruns = 1
            keep(res, name, attempt + 1)
            log(res, {"batch": name, "rerun": "failed batch, run once more (run 7 rule)", "attempt": attempt + 1})
            continue
        if not ci or ci_reruns == 2:
            return rc
        ci_reruns += 1
    return rc


def keep(res, name, attempt):
    """Move a failed attempt's hyperfine files to hyperfine-failed/<name>-attempt<N>.*, so the re-run cannot
    overwrite them."""
    dest = res / "hyperfine-failed"
    dest.mkdir(exist_ok=True)
    for ext in ("json", "txt"):
        f = res / "hyperfine" / f"{name}.{ext}"
        if f.exists():
            f.rename(dest / f"{name}-attempt{attempt}.{ext}")


def server_cpu_s(url):
    """Cumulative CPU seconds (user + system, all threads) of the process listening on the legivel URL's port; None
    when not found. Run 7: sampled around each legivel batch for the CPU-per-request column."""
    port = urllib.parse.urlparse(url).port or 80
    pid = subprocess.run(["lsof", "-nP", f"-iTCP:{port}", "-sTCP:LISTEN", "-t"], capture_output=True, text=True).stdout.split()
    if not pid:
        return None
    out = subprocess.run(["ps", "-o", "time=", "-p", pid[0]], capture_output=True, text=True).stdout.strip()
    secs = 0.0
    for part in out.replace("-", ":").split(":"):
        secs = secs * 60 + float(part)
    return secs


def with_server_cpu(res, name, url, requests, fn):
    """Run fn() and append the server's CPU seconds for it to legivel-server-cpu.csv (batch, requests, cpu_s,
    cpu_ms_per_request). Requests counts warm-ups too: the server spends CPU on every one."""
    c0 = server_cpu_s(url)
    rc = fn()
    c1 = server_cpu_s(url)
    f = res / "legivel-server-cpu.csv"
    new = not f.exists()
    with open(f, "a") as fh:
        if new:
            fh.write("batch,requests,cpu_s,cpu_ms_per_request\n")
        if c0 is not None and c1 is not None:
            fh.write(f"{name},{requests},{c1 - c0:.2f},{1000 * (c1 - c0) / requests:.1f}\n")
    return rc


class Legivel:
    def __init__(self, tmp):
        url, key = os.environ.get("LEGIVEL_API_URL"), os.environ.get("LEGIVEL_API_KEY")
        if not url or not key:
            sys.exit("LEGIVEL_API_URL and LEGIVEL_API_KEY must be set for legivel batches")
        host = urllib.parse.urlparse(url).hostname
        if host not in ("localhost", "127.0.0.1", "::1"):
            sys.exit(f"refusing LEGIVEL_API_URL host {host!r}: this run is local only")
        self.url = url.rstrip("/") + "/v1/render"
        self.auth = Path(tmp) / "auth-header"
        self.auth.touch(mode=0o600)
        host = os.environ.get("LEGIVEL_API_HOST")
        self.auth.write_text(f"Authorization: Bearer {key}\n" + (f"Host: {host}\n" if host else ""))
        self.spacing = float(os.environ.get("LEGIVEL_SPACING_S", "0"))
        self.tmp = Path(tmp)

    def cmd(self, out, body, hdr):
        return (f"timeout 300 curl -sS --fail --max-time 300 -o {out} -D {hdr} -H @{self.auth} "
                f"-H 'Content-Type: application/json' --data-binary @{body} {self.url}")


def warm_batch(res, outs, tc, doc, legivel, tmp):
    tool, cfg = tc.split("/")
    src = source(tool, doc)
    od = outs / tool
    od.mkdir(parents=True, exist_ok=True)
    out = (od / f"{cfg}-{docname(doc)}.pdf").relative_to(ROOT)
    name = f"{tool}-{cfg}-{docname(doc)}"
    if tool == "legivel":
        body, hdr = Path(tmp) / "body.json", Path(tmp) / "headers.txt"
        prep = f"sleep {legivel.spacing}; " if legivel.spacing else ""
        prep += f"rm -f {out}; python3 bench/tools/legivel-body.py {LEGIVEL_BODY_OPTS[cfg]}{src} {body}"
        conclude = (f"awk -v d={docname(doc)} 'tolower($0) ~ /^server-timing/ {{gsub(\"\\r\", \"\"); print d \",\" $0}}' {hdr}"
                    f" >> {res.relative_to(ROOT)}/legivel-server-timing-{cfg}.csv; "
                    f"awk -v d={docname(doc)} 'tolower($0) ~ /^(http\\/|x-legivel-standards|x-legivel-warnings)/ {{gsub(\"\\r\", \"\"); printf \"%s,%s|\", d, $0}} END {{print \"\"}}' {hdr}"
                    f" >> {res.relative_to(ROOT)}/legivel-response-{cfg}.csv")
        return batch(res, name, lambda: with_server_cpu(res, name, legivel.url, 1 if DRY else 23, lambda: hyperfine(  # 3 warm-ups + 20 runs
            res, name, legivel.cmd(out, body, hdr), prepare=prep, conclude=conclude)))
    if cfg.endswith("-warm-browser") or cfg.endswith("-warm-page"):
        base = cfg.removesuffix("-warm-browser").removesuffix("-warm-page")
        mode = ["warm-page"] if cfg.endswith("-warm-page") else []
        port = str(random.Random(name).randint(20000, 29999))

        def fn():
            srv = subprocess.Popen(["node", "bench/chrome-print-server.mjs", base, port] + mode, stdout=subprocess.PIPE, text=True, cwd=ROOT)
            try:
                if srv.stdout.readline().strip() != f"ready {port}":
                    return 99
                return hyperfine(res, name, f"timeout 300 curl -sS --fail --max-time 300 -o {out} --data-binary @{src} http://127.0.0.1:{port}/render",
                                 prepare=f"rm -f {out}")
            finally:
                srv.terminate()
                srv.wait(timeout=30)
        return batch(res, name, fn)
    return batch(res, name, lambda: hyperfine(res, name, f"timeout 300 bench/convert.sh {tool} {cfg} {src} {out}", prepare=f"rm -f {out}"))


def cold_batch(res, outs, tc, tmp):
    tool, cfg = tc.split("/")
    cache = Path(tmp) / "cold-cache"
    conf = Path(tmp) / "cold-fonts.conf"
    subprocess.run([str(HERE / "tools/cold-fonts-conf.sh"), str(cache), str(conf)], check=True)
    env = dict(os.environ, XDG_CACHE_HOME=str(cache), FONTCONFIG_FILE=str(conf), TYPST_PACKAGE_CACHE_PATH=str(cache / "typst"))
    out = Path(tmp) / f"cold-{tool}-{cfg}.pdf"
    name = f"cold-{tool}-{cfg}-full"
    prep = f"rm -rf {cache} {out}; mkdir -p {cache}"
    return batch(res, name, lambda: hyperfine(res, name, f"timeout 300 bench/convert.sh {tool} {cfg} corpus/full.md {out}",
                                              prepare=prep, warmup=0, runs=10, env=env))


def cold_legivel(res, tmp):
    """legivel cold: full.md, 10 runs; before each, tools/legivel-cold.sh starts a fresh server on LEGIVEL_COLD_PORT
    and waits for /health (not timed). The request is the warm request (fresh nonce, default features)."""
    port = os.environ.get("LEGIVEL_COLD_PORT", "8084")
    env = dict(os.environ, LEGIVEL_COLD_PORT=port, LEGIVEL_COLD_PIDFILE=str(Path(tmp) / "cold-server.pid"))
    legivel = Legivel(tmp)
    legivel.url = f"http://127.0.0.1:{port}/v1/render"
    body, hdr = Path(tmp) / "cold-body.json", Path(tmp) / "cold-headers.txt"
    out = Path(tmp) / "cold-legivel-default.pdf"
    prep = f"bench/tools/legivel-cold.sh restart; rm -f {out}; python3 bench/tools/legivel-body.py corpus/full.md {body}"
    name = "cold-legivel-default-full"
    conclude = (f"awk -v d=full 'tolower($0) ~ /^server-timing/ {{gsub(\"\\r\", \"\"); print d \",\" $0}}' {hdr}"
                f" >> {res.relative_to(ROOT)}/legivel-server-timing-cold.csv")
    try:
        return batch(res, name, lambda: hyperfine(res, name, legivel.cmd(out, body, hdr), prepare=prep, conclude=conclude,
                                                  warmup=0, runs=10, env=env))
    finally:
        subprocess.run([str(HERE / "tools/legivel-cold.sh"), "stop"], env=env, cwd=ROOT)


def cold_start_legivel(res, tmp):
    """legivel cold start INCLUDING server start (run 7, the audit of run 6): each timed command starts a fresh server,
    polls /health, then sends the full.md request; the server is stopped in --prepare. The time is «server start +
    first request», the row comparable with the CLI cold runs. The shell wrapper (tmp/run.sh) adds one `sh` start to
    every run (a few ms; the CLI rows also start convert.sh through sh)."""
    port = os.environ.get("LEGIVEL_COLD_PORT", "8084")
    pid = Path(tmp) / "cold-start-server.pid"
    env = dict(os.environ, LEGIVEL_COLD_PORT=port, LEGIVEL_COLD_PIDFILE=str(pid))
    legivel = Legivel(tmp)
    legivel.url = f"http://127.0.0.1:{port}/v1/render"
    body, hdr = Path(tmp) / "cold-start-body.json", Path(tmp) / "cold-start-headers.txt"
    out = Path(tmp) / "cold-start-legivel-default.pdf"
    run = Path(tmp) / "cold-start-run.sh"
    run.write_text(f"bench/tools/legivel-cold.sh restart || exit 1\nexec {legivel.cmd(out, body, hdr)}\n")
    prep = f"sh -c 'bench/tools/legivel-cold.sh stop; rm -f {out}; python3 bench/tools/legivel-body.py corpus/full.md {body}'"
    name = "cold-start-legivel-default-full"
    try:
        return batch(res, name, lambda: hyperfine(res, name, f"sh {run}", prepare=prep, warmup=0, runs=10, env=env))
    finally:
        subprocess.run([str(HERE / "tools/legivel-cold.sh"), "stop"], env=env, cwd=ROOT)


def a11y_render(res, outs, a, tmp):
    """Accessible variant (module docstring): one untimed render per (config, document), before any timed batch. The
    untimed hyperfine records go to <results>/a11y-untimed/, never next to timed batches. Returns the Typst UA-1
    batches that wrote a PDF; they join the shuffled warm batches («timed wherever it writes a file»)."""
    batches = [(tc, doc) for tc in A11Y_CONFIGS for doc in A11Y_DOCS if a.only in f"{tc} {doc}"]
    random.Random(a.seed + 2).shuffle(batches)
    legivel = Legivel(tmp) if any(tc.startswith("legivel") for tc, _ in batches) else None
    log(res, {"phase": "a11y-untimed", "corpus": A11Y_CORPUS, "order": [f"{tc} {doc}" for tc, doc in batches]})
    global DRY
    dry, DRY = DRY, True  # one run, no warm-ups
    try:
        for tc, doc in batches:
            warm_batch(res / "a11y-untimed", outs, tc, doc, legivel, tmp)
    finally:
        DRY = dry
    timed = [(tc, doc) for tc, doc in batches if tc.endswith("/best-effort-ua1")
             and (outs / tc.split("/")[0] / f"{tc.split('/')[1]}-{docname(doc)}.pdf").exists()]
    log(res, {"phase": "a11y-untimed done", "typst_ua1_wrote": [doc for _, doc in timed],
              "typst_ua1_refused": [doc for tc, doc in batches if tc.endswith("/best-effort-ua1") and (tc, doc) not in timed]})
    return timed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("results")
    ap.add_argument("outputs")
    ap.add_argument("--seed", type=int, default=202611097)
    ap.add_argument("--phase", default="all")
    ap.add_argument("--only", default="")
    ap.add_argument("--a11y-corpus", default="a11y", choices=["a11y", "a11y-noformula"])
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--speed-doc", default="common", choices=["common", "common-nofootnotes"],
                    help="common-nofootnotes (corpus/candidates) replaces common in every warm batch")
    a = ap.parse_args()
    global A11Y_CORPUS, DRY
    A11Y_CORPUS, DRY = a.a11y_corpus, a.dry
    if a.speed_doc != "common":
        DOCS[DOCS.index("common")] = "candidates/common-nofootnotes"
    if DRY and a.phase not in ("warm", "a11y", "all"):
        sys.exit("--dry runs the warm and a11y phases only")
    res, outs = Path(a.results).resolve(), Path(a.outputs).resolve()
    (res / "hyperfine").mkdir(parents=True, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="md-local-")
    log(res, {"phase": "session start", "quiet": quiet.wait_quiet(enforce=not DRY, load=True)})  # run 8
    try:
        configs = CLI + WARM_BROWSER + SERVICE
        # Accessible variant first (untimed renders), so the Typst UA-1 batches that write a PDF join the warm shuffle.
        timed_a11y = a11y_render(res, outs, a, tmp) if a.phase in ("all", "a11y") else []
        if a.phase == "a11y":
            random.Random(a.seed + 3).shuffle(timed_a11y)
            legivel = None
            log(res, {"phase": "a11y-timed", "order": [f"{tc} {doc}" for tc, doc in timed_a11y]})
            for tc, doc in timed_a11y:
                warm_batch(res, outs, tc, doc, legivel, tmp)
        if a.phase in ("all", "warm"):
            batches = [(tc, doc) for tc in configs for doc in DOCS if a.only in f"{tc} {doc}"]
            batches += timed_a11y
            batches += [(tc, doc) for tc in RTL_CONFIGS for doc in RTL_DOCS if a.only in f"{tc} {doc}"]
            batches += [(tc, doc) for tc in STATIC for doc in STATIC_DOCS if a.only in f"{tc} {doc}"]
            batches += [(tc, doc) for tc in CACHE for doc in CACHE_DOCS if a.only in f"{tc} {doc}"]
            batches += [(tc, doc) for tc, doc in PASS3_PAIR if a.only in f"{tc} {doc}"]
            legivel = Legivel(tmp) if any(tc.startswith("legivel") for tc, _ in batches) else None
            random.Random(a.seed).shuffle(batches)
            log(res, {"phase": "warm", "seed": a.seed, "order": [f"{tc} {doc}" for tc, doc in batches]})
            for tc, doc in batches:
                warm_batch(res, outs, tc, doc, legivel, tmp)
        if DRY:
            log(res, {"phase": "done (dry)", "state": runner_snapshot()["state"]})
            return
        if a.phase in ("all", "cold"):
            cold = [tc for tc in CLI if a.only in tc]
            random.Random(a.seed + 1).shuffle(cold)
            log(res, {"phase": "cold", "order": cold})
            for tc in cold:
                cold_batch(res, outs, tc, tmp)
            if os.environ.get("LEGIVEL_COLD") == "1" and a.only in "legivel/default":
                cold_legivel(res, tmp)
                cold_start_legivel(res, tmp)
        if a.phase in ("all", "rss"):
            (res / "rss").mkdir(exist_ok=True)
            for tc in CLI:
                tool, cfg = tc.split("/")
                with open(res / "rss" / f"{tool}-{cfg}-full.txt", "w") as f:
                    before = runner_snapshot()
                    subprocess.run(["/usr/bin/time", "-l", "timeout", "300", "bench/convert.sh", tool, cfg,
                                    "corpus/full.md", str(Path(tmp) / "rss.pdf")], stderr=f, stdout=subprocess.DEVNULL, cwd=ROOT)
                    after = runner_snapshot()
                    log(res, {"batch": f"rss-{tool}-{cfg}-full", "before": before["state"], "after": after["state"],
                              "ci_activity": bool(before["busy_slots"] or after["busy_slots"] or after["jobs_started_total"] != before["jobs_started_total"])})
        log(res, {"phase": "done", "state": runner_snapshot()["state"]})
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
