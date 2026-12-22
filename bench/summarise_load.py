#!/usr/bin/env python3
"""Tables from run_extra.py's load.jsonl (and idle.json): every tool on the test computer.
Usage: summarise_load.py <results-dir>"""
import json
import sys
from pathlib import Path

res = Path(sys.argv[1])
recs = [json.loads(l) for l in open(res / "load.jsonl")]
timed = {(r["target"], r["level"]): r for r in recs if r["pass"] == "timed"}
mem = {(r["target"], r["level"]): r for r in recs if r["pass"] == "memory"}
idle = json.loads((res / "idle.json").read_text()) if (res / "idle.json").exists() else {}
levels = sorted({r["level"] for r in recs})
trial = any(r.get("trial") for r in recs)


def f(v, unit="", nd=3):
    return "n/a" if v is None else (f"{v:.{nd}f}{unit}" if isinstance(v, float) else f"{v}{unit}")


def cell(t, lv, key, unit="", nd=3):
    r = timed.get((t, lv))
    if not r:
        return "not run"
    if r["failed"]:
        return f"{r['failed']}/{r['requests']} failed"
    return f(r.get(key), unit, nd)


out = []
if trial:
    out.append("**TRIAL: the machine was not quiet (build jobs running); never a published result.**\n")
out.append("## Every tool on this Mac\n")
out.append("Documents per minute / median seconds. «serial»: one tab by design. A level with any failed request shows "
           "its failure count and no times.\n")
out.append("| Tool, setup | Run type | " + " | ".join(f"{lv} at once" for lv in levels) + " |")
out.append("|---|---|" + "---:|" * len(levels))
targets = sorted({t for t, _ in timed},
                 key=lambda t: (timed.get((t, 1), {}).get("median_s") or 99))
for t in targets:
    kind = "running service" if t == "legivel/default" or t.split("/")[1].endswith(("-concurrent", "-warm-page")) else "new process"
    if t.endswith("-warm-page"):
        kind += ", serial"
    cells = []
    for lv in levels:
        r = timed.get((t, lv))
        cells.append("not run" if not r else (f"{r['failed']}/{r['requests']} failed" if r["failed"] else
                                               f"{r['docs_per_min']:.0f} / {r['median_s']:.3f}"))
    out.append(f"| {t} | {kind} | " + " | ".join(cells) + " |")
out.append("")
out.append("## CPU and memory on this Mac (untimed memory pass)\n")
out.append("CPU per document: CLI rows `wait4` (process and children); services the per-process `ps` sum minus idle "
           "start (Chrome) or the listening process (legivel). Memory, MB of 10^6 bytes: peak tree sum (upper bound) / "
           "largest single process.\n")
out.append("| Tool, setup | " + " | ".join(f"{lv} at once: CPU s/doc, memory MB" for lv in levels) + " |")
out.append("|---|" + "---:|" * len(levels))
for t in targets:
    cells = []
    for lv in levels:
        r, rt = mem.get((t, lv)), timed.get((t, lv))
        if not r:
            cells.append("not run")
            continue
        cpu = r.get("service_cpu_s_per_doc", r.get("cpu_s_per_doc"))
        cells.append(f"{f(cpu)}; {f(r.get('mem_peak_tree_rss_mb'), '', 0)} / {f(r.get('mem_peak_single_rss_mb'), '', 0)}")
    out.append(f"| {t} | " + " | ".join(cells) + " |")
if idle:
    out.append("\nIdle services: " + "; ".join(
        f"{k}: start CPU {v.get('start_stop_cpu_s_median', 'n/a')} s, idle tree {v.get('idle_tree_rss_mb_median', v.get('peak_tree_rss_mb'))} MB"
        for k, v in idle.items()))
(res / "load-tables.md").write_text("\n".join(out) + "\n")
print("\n".join(out))
