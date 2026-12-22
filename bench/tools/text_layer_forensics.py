#!/usr/bin/env python3
"""Text-layer forensics (run 4, the audit of run 3 findings 7 and C): per font, how many ToUnicode entries map to
U+FFFD, and how many /ActualText spans the page content carries and whether each decodes to text found verbatim in
the source. Applied the same way to every tool's Arabic and Devanagari feature output.
Usage: text_layer_forensics.py <out.csv> <src.md>:<pdf> ...
"""
import csv
import re
import sys
import unicodedata

import pymupdf


def tounicode_stats(doc):
    out = {}
    for page in doc:
        for f in page.get_fonts(full=True):
            xref, name = f[0], f[3]
            if name in out:
                continue
            t, v = doc.xref_get_key(xref, "ToUnicode")
            if t != "xref":
                # Type0: ToUnicode sits on the top font; nothing else to read
                out[name] = (0, 0)
                continue
            cm = doc.xref_stream(int(v.split()[0])).decode("latin1")
            total = fffd = 0
            for blk in re.findall(r"beginbfchar(.*?)endbfchar", cm, re.S):
                for src, dst in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", blk):
                    total += 1
                    fffd += dst.upper() == "FFFD"
            for blk in re.findall(r"beginbfrange(.*?)endbfrange", cm, re.S):
                for a, b, dst in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", blk):
                    n = int(b, 16) - int(a, 16) + 1
                    total += n
                    fffd += n if dst.upper() == "FFFD" else 0
            out[name] = (total, fffd)
    return out


def actualtext(doc, src):
    spans = ok = 0
    norm = lambda s: re.sub(r"\s+", " ", unicodedata.normalize("NFC", s)).strip()
    srcn = norm(src)
    for page in doc:
        for xref in page.get_contents():
            data = doc.xref_stream(xref).decode("latin1")
            for m in re.finditer(r"/ActualText\s*(<[0-9A-Fa-f\s]+>|\((?:\\.|[^\\)])*\))", data):
                spans += 1
                raw = m.group(1)
                if raw.startswith("<"):
                    b = bytes.fromhex(re.sub(r"\s", "", raw[1:-1]))
                    s = b[2:].decode("utf-16-be", "replace") if b[:2] == b"\xfe\xff" else b.decode("latin1")
                else:
                    s = raw[1:-1]
                ok += norm(s) in srcn if norm(s) else 0
    return spans, ok


rows = []
for arg in sys.argv[2:]:
    src_path, pdf = arg.split(":", 1)
    doc = pymupdf.open(pdf)
    src = open(src_path, encoding="utf-8").read()
    tu = tounicode_stats(doc)
    sp, ok = actualtext(doc, src)
    for name, (total, fffd) in sorted(tu.items()):
        rows.append({"pdf": pdf, "font": name, "tounicode_entries": total, "to_fffd": fffd,
                     "actualtext_spans": sp, "actualtext_found_in_source": ok})
with open(sys.argv[1], "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print(len(rows), "rows")
