#!/usr/bin/env python3
"""Process-tree memory and CPU, one method for every row (run 8; the audit of run 7 method 4).

Units: MB = 1,000,000 bytes in every key (ps reports KiB; converted).
Memory: a sampler polls `ps -A -o pid=,ppid=,rss=` every INTERVAL_S and sums the resident memory (RSS) of the root
process and all its live descendants. It reports the peak tree sum and the peak of the largest single process, so a
CLI that starts Chrome (md-to-pdf) and a service (legivel, the Chrome print server) are measured the same way. RSS
counts shared pages once per process, so a tree sum is an upper bound; the largest single process is the lower bound.
Both are reported. Polling misses peaks shorter than the interval, and the ps calls slow the measured run (md-to-pdf
full.md: 3.6 s sampled against 2.9 s), so memory runs are never timed runs. The exact largest-single figure comes
from wait4's ru_maxrss (below).

CPU, two methods, each where it was validated (10 Nov cross-check, speed document):
- CLI rows: user + system seconds from os.wait4() on the root when it exits; it includes every descendant that was
  waited for. Self-test (below) 1.03 s for 1.0 s burned. Against the ps method on the same run: md-to-pdf
  best-effort 1.51 / 1.41 s, Chrome new process 1.22 / 1.16, Typst 0.52 / 0.50, WeasyPrint 1.73 / 1.69.
- Services (the Chrome print server; legivel is one process): the Sampler's `tree_cpu_s_last_seen`, the sum over
  every process seen in the tree of its last-sampled `ps` CPU time. wait4 does not work here: Chrome's helper
  processes are not reaped into the server's rusage (12 requests: wait4 3.17 s, ps sum 5.51 s over 31 processes). The
  ps sum misses CPU spent after a process's last sample, so it is a lower bound, about 4-7 % low on the CLI runs.
  Subtract the same method's idle start-stop CPU to get CPU per document.

Usage:
  proc_tree.py run <out.json> -- <command...>      run a command, sample its tree, write wall, CPU, peak memory
  proc_tree.py selftest                            check CPU accounting through two levels of children
Library: Sampler(pid).start() / .stop() -> dict; run_measured(argv) -> dict.
"""
import json
import os
import subprocess
import sys
import threading
import time

INTERVAL_S = float(os.environ.get("PROC_TREE_INTERVAL_S", "0.05"))


def ps_secs(t):
    v = 0.0
    for part in t.replace("-", ":").split(":"):
        v = v * 60 + float(part)
    return v


def tree_sample(root):
    """(sum RSS KiB, largest RSS KiB, {pid: CPU seconds}) for root and its live descendants."""
    out = subprocess.run(["ps", "-A", "-o", "pid=,ppid=,rss=,time="], capture_output=True, text=True).stdout
    kids, rss, cpu = {}, {}, {}
    for ln in out.splitlines():
        parts = ln.split()
        if len(parts) != 4:
            continue
        pid, ppid, r = map(int, parts[:3])
        kids.setdefault(ppid, []).append(pid)
        rss[pid], cpu[pid] = r, ps_secs(parts[3])
    seen, stack = [], [root]
    while stack:
        p = stack.pop()
        if p in rss and p not in seen:
            seen.append(p)
            stack.extend(kids.get(p, []))
    vals = [rss[p] for p in seen]
    return sum(vals), max(vals, default=0), {p: cpu[p] for p in seen}


def tree_rss_kb(root):
    tree, single, cpu = tree_sample(root)
    return tree, single, len(cpu)


class Sampler:
    def __init__(self, pid, interval=INTERVAL_S):
        self.pid, self.interval = pid, interval
        self.peak_tree = self.peak_single = self.peak_procs = self.samples = 0
        self.cpu = {}  # pid -> last-seen CPU seconds
        self._stop = threading.Event()
        self._t = threading.Thread(target=self._loop, daemon=True)

    def _loop(self):
        while not self._stop.is_set():
            tree, single, cpu = tree_sample(self.pid)
            n = len(cpu)
            for p, c in cpu.items():
                self.cpu[p] = max(self.cpu.get(p, 0.0), c)
            if n:
                self.samples += 1
                self.peak_tree, self.peak_single = max(self.peak_tree, tree), max(self.peak_single, single)
                self.peak_procs = max(self.peak_procs, n)
            self._stop.wait(self.interval)

    def start(self):
        self._t.start()
        return self

    def stop(self):
        self._stop.set()
        self._t.join()
        return {"peak_tree_rss_mb": round(self.peak_tree * 1024 / 1e6, 1), "peak_single_rss_mb": round(self.peak_single * 1024 / 1e6, 1),
                "peak_processes": self.peak_procs, "samples": self.samples, "interval_s": self.interval,
                "tree_cpu_s_last_seen": round(sum(self.cpu.values()), 3), "processes_seen": len(self.cpu)}


def wait_rusage(proc):
    """Reap proc with wait4: (exit code, CPU seconds of it and its waited-for descendants, largest single process's
    peak RSS in MB of 10^6 bytes, the unit of run 7's memory table). ru_maxrss is exact (kernel-kept), the figure run 7 reported from /usr/bin/time -l; bytes on macOS,
    KB on Linux."""
    _, status, ru = os.wait4(proc.pid, 0)
    proc.returncode = os.waitstatus_to_exitcode(status)
    maxrss = ru.ru_maxrss / (1e6 if sys.platform == "darwin" else 1e6 / 1024)
    return proc.returncode, ru.ru_utime + ru.ru_stime, round(maxrss, 1)


def run_measured(argv, cwd=None, env=None, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL):
    t0 = time.perf_counter()
    p = subprocess.Popen(argv, cwd=cwd, env=env, stdout=stdout, stderr=stderr)
    s = Sampler(p.pid).start()
    rc, cpu, maxrss = wait_rusage(p)
    wall = time.perf_counter() - t0
    return dict(s.stop(), rc=rc, wall_s=round(wall, 3), cpu_s=round(cpu, 3), max_single_rss_mb_exact=maxrss)


SELFTEST_CHILD = "import time\nt=time.process_time()\nwhile time.process_time()-t<0.5: pass\n"
SELFTEST_PARENT = ("import subprocess,sys\nps=[subprocess.Popen([sys.executable,'-c',%r]) for _ in range(2)]\n"
                   "[p.wait() for p in ps]\n") % SELFTEST_CHILD


def selftest():
    """A parent starts two children that each burn 0.5 s of CPU and exit before the parent does. wait4 on the parent
    must report about 1.0 s plus interpreter starts (3 Python starts, about 0.03-0.1 s each)."""
    r = run_measured([sys.executable, "-c", SELFTEST_PARENT])
    ok = 1.0 <= r["cpu_s"] <= 1.5 and r["rc"] == 0
    print(json.dumps(dict(r, expected_cpu_s="1.0-1.5", ok=ok)))
    return 0 if ok else 1


if __name__ == "__main__":
    if sys.argv[1:2] == ["selftest"]:
        sys.exit(selftest())
    if sys.argv[1:2] == ["run"] and "--" in sys.argv:
        out, argv = sys.argv[2], sys.argv[sys.argv.index("--") + 1:]
        r = run_measured(argv)
        r["command"] = argv
        with open(out, "w") as f:
            json.dump(r, f)
        sys.exit(r["rc"])
    sys.exit(__doc__)
