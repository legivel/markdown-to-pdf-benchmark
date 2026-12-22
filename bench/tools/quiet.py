#!/usr/bin/env python3
"""Quiet-machine guard. The test computer also runs our build jobs, in containers. They are switched off for a
benchmark session, and this guard checks it.

check(load=True): one reading: the 1-minute load average, the build containers running (`container list`; other
  containers are counted), the state line of runner-state.sh. quiet = no build container runs (an unreadable
  container list counts as busy) and, when load=True, load1 <= LOAD_MAX.
wait_quiet(enforce, load): poll every 5 s for up to QUIET_WAIT_S. enforce=True: exit when still not quiet (the run
  stops rather than measuring a busy machine; its log says why). enforce=False (dry runs): report only.
The load limit applies once, before a session's first batch (load=True): the benchmark's own batches raise the
1-minute average (2.7 to 4.1 in 25 s of a dry run), so a per-batch limit would measure the harness. Before every
batch the guard enforces «no build container» only and logs the load.
LOAD_MAX (env, default 2.0) and QUIET_WAIT_S (env, default 600) are parameters, logged with every reading. 2.0 is
set from idle readings with the build jobs off (10 Nov 2026): the 1-minute load settled at 1.0-1.6 with the desktop
session and two other containers running, so 0.5 is never reached on this computer.
"""
import json
import os
import subprocess
import sys
import time
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOAD_MAX = float(os.environ.get("LOAD_MAX", "2.0"))
QUIET_WAIT_S = float(os.environ.get("QUIET_WAIT_S", "600"))


def containers():
    """(build containers running, other containers running by name) or (None, None) when unreadable. Only the build
    containers count; other containers on this computer are logged, not judged."""
    try:
        r = subprocess.run(["container", "list"], capture_output=True, text=True, timeout=20)
    except (FileNotFoundError, subprocess.TimeoutExpired) as e:
        return (0, []) if isinstance(e, FileNotFoundError) else (None, None)
    if r.returncode != 0:
        return None, None  # unreadable: check() counts it as busy
    names = [ln.split()[0] for ln in r.stdout.splitlines()[1:] if ln.strip()]
    return sum(1 for n in names if n.startswith("build-job")), [n for n in names if not n.startswith("build-job")]


def check(load=True):
    load1 = os.getloadavg()[0]
    c, others = containers()
    state = subprocess.run([str(HERE.parent / "runner-state.sh")], capture_output=True, text=True).stdout.strip()
    return {"load1": round(load1, 2), "load_max": LOAD_MAX if load else None, "ci_containers_running": c,
            "other_containers": others,
            "quiet": c == 0 and (not load or load1 <= LOAD_MAX), "state": state}


def wait_quiet(enforce=True, load=False):
    t0 = time.time()
    while True:
        q = check(load)
        q["waited_s"] = round(time.time() - t0, 1)
        if q["quiet"] or not enforce:
            return q
        if q["waited_s"] >= QUIET_WAIT_S:
            sys.exit(f"not quiet after {QUIET_WAIT_S:.0f} s: {json.dumps(q)}")
        time.sleep(5)


def listening_pid(url):
    port = urllib.parse.urlparse(url).port or 80
    pid = subprocess.run(["lsof", "-nP", f"-iTCP:{port}", "-sTCP:LISTEN", "-t"], capture_output=True, text=True).stdout.split()
    return int(pid[0]) if pid else None


if __name__ == "__main__":
    q = check()
    print(json.dumps(q))
    sys.exit(0 if q["quiet"] else 1)
