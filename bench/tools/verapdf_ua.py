#!/usr/bin/env python3
"""veraPDF validation (METHOD.md; reported, not gated). Run 6, 2026-11-09.

Files: the full.md output of every tool and config (as in the run 4), plus every legivel output (every
document, run-6 scope gap «veraPDF on files other than full.md»), plus legivel's PDF/A-4 request
(`archive-full.pdf`, made untimed after the run).
Profiles: every file against PDF/UA-1 and PDF/UA-2, as before (veraPDF validates against the profile given, whatever
the file claims), and also against each standard the file claims in its XMP metadata (pdfuaid:part, pdfaid:part +
conformance), so that a tool is judged on what it says it meets (the audit of run 4 finding 2).
Columns: claims (what the XMP says), flavour, compliant, failed rules and checks.
Run 7: also every output on the accessible variant (`<config>-a11y-<doc>.pdf`), every tool.
Usage: verapdf_ua.py <outputs-dir> <out.csv>
"""
import csv
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

import pymupdf


def claims(pdf):
    """veraPDF flavours the file claims in its XMP: ua1/ua2 from pdfuaid:part, PDF/A from pdfaid:part + conformance."""
    try:
        xmp = pymupdf.open(pdf).get_xml_metadata() or ""
    except Exception:
        return []
    out = []
    ua = re.search(r"pdfuaid:part(?:>|=\")\s*(\d)", xmp)
    if ua:
        out.append(f"ua{ua.group(1)}")
    pa = re.search(r"pdfaid:part(?:>|=\")\s*(\d)", xmp)
    if pa:
        conf = re.search(r"pdfaid:conformance(?:>|=\")\s*([A-Za-z])", xmp)
        out.append(pa.group(1) + (conf.group(1).lower() if conf and pa.group(1) != "4" else ""))
        if pa.group(1) == "4" and conf and conf.group(1).upper() in ("E", "F"):
            out[-1] = "4" + conf.group(1).lower()
    return out


def doc_of(p):
    stem = p.stem
    if "-a11y-" in stem:  # run 7: accessible variant, <config>-a11y-<doc>
        cfg, doc = stem.split("-a11y-", 1)
        return cfg, "a11y-" + doc
    for d in ("rtl-full-part3", "rtl-full", "full-part1", "full-part2", "full-part3", "full", "common-nofootnotes", "common"):
        if stem.endswith("-" + d):
            return stem[: -len(d) - 1], d
    m = re.search(r"-(rtl-feature-[a-z-]+|feature-[a-z-]+)$", stem)
    if m:
        return stem[: m.start()], m.group(1)
    return stem, ""


outs, dest = Path(sys.argv[1]), Path(sys.argv[2])
pdfs = sorted({p for p in outs.glob("*/*-full.pdf") if not p.stem.endswith("rtl-full") and "-a11y-" not in p.stem}
              | set(outs.glob("legivel/*.pdf"))
              | set(outs.glob("*/*-a11y-*.pdf")))  # run 7: every output on the accessible variant
by_flavour = defaultdict(list)
claimed = {}
for p in pdfs:
    claimed[p.resolve()] = claims(p)
    for fl in {"ua1", "ua2", *claimed[p.resolve()]}:
        by_flavour[fl].append(p)

rows = []
for fl, files in sorted(by_flavour.items()):
    for i in range(0, len(files), 40):
        chunk = files[i:i + 40]
        r = subprocess.run(["verapdf", "-f", fl, "--format", "json", "--maxfailuresdisplayed", "1", *map(str, chunk)],
                           capture_output=True, text=True)
        jobs = json.loads(r.stdout)["report"]["jobs"]
        for job in jobs:
            name = Path(job["itemDetails"]["name"])
            cfg, doc = doc_of(name)
            base = {"tool": name.parent.name, "config": cfg, "doc": doc, "claims": " ".join(claimed[name.resolve()]),
                    "flavour": fl}
            vr = job.get("validationResult")
            vr = vr[0] if isinstance(vr, list) else vr
            if not vr:
                rows.append({**base, "compliant": "error", "failed_rules": "", "failed_checks": "",
                             "rules": job.get("taskException", {}).get("exceptionMessage", "")[:200]})
                continue
            det = vr["details"]
            failed = [f"{s.get('clause')}-{s.get('testNumber')}" for s in det.get("ruleSummaries", []) if s.get("ruleStatus") == "FAILED"]
            rows.append({**base, "compliant": str(vr["compliant"]).lower(), "failed_rules": det.get("failedRules"),
                         "failed_checks": det.get("failedChecks"), "rules": " ".join(failed[:40])})
rows.sort(key=lambda r: (r["tool"], r["config"], r["doc"], r["flavour"]))
with open(dest, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["tool", "config", "doc", "claims", "flavour", "compliant", "failed_rules", "failed_checks", "rules"])
    w.writeheader()
    w.writerows(rows)
print(len(rows), "rows")
