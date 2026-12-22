#!/usr/bin/env python3
"""Contact sheet of page 1 of every <outputs>/*/*-<doc>.pdf (for the visual checks of visual.csv).
Usage: montage.py <outputs-dir> <doc> <out.png> [dpi]"""
import sys
from pathlib import Path

import pymupdf

outs, doc, dest = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
dpi = int(sys.argv[4]) if len(sys.argv) > 4 else 45
pdfs = [p for p in sorted(outs.glob(f"*/*-{doc}.pdf")) if not (doc.startswith("feature") and "rtl-" in p.stem)
        and not any(c in p.stem for c in ("cache-", "nonce-in-blocks"))]
pix = [pymupdf.open(p)[0].get_pixmap(dpi=dpi) for p in pdfs]
cols = 5
w, h = max(p.width for p in pix), max(p.height for p in pix) + 14
out = pymupdf.open()
page = out.new_page(width=cols * w, height=((len(pix) + cols - 1) // cols) * h)
for i, (p, pm) in enumerate(zip(pdfs, pix)):
    x, y = (i % cols) * w, (i // cols) * h
    page.insert_text((x + 2, y + 10), f"{p.parent.name}/{p.stem}", fontsize=7)
    page.insert_image(pymupdf.Rect(x, y + 14, x + pm.width, y + 14 + pm.height), pixmap=pm)
page.get_pixmap(dpi=72).save(dest)
print(len(pdfs), "pages")
