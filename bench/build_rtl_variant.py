#!/usr/bin/env python3
"""Right-to-left corpus variant (run 3, the audit of run 2 finding 3): every corpus file that contains
the Arabic notice, with the notice (its Arabic heading to its last line) wrapped in each tool's documented
direction markup. The plain corpus is not changed.

  corpus/rtl-pandoc/<doc>.md  Pandoc fenced div `::: {lang=ar dir=rtl}` (Pandoc manual, "Divs and Spans" and the
                              `dir` variable; read by the Pandoc + Typst and Pandoc + WeasyPrint routes. Typst gets
                              `#set text(lang: "ar")` from Pandoc and derives right-to-left from the language).
  corpus/rtl-html/<doc>.md    HTML block `<div dir="rtl" lang="ar">` … `</div>` (HTML `dir` attribute; CommonMark
                              keeps Markdown between the blank lines; read by the browser routes: Chrome print,
                              the warm-browser services, md-to-pdf). legivel gets this variant too (it reads
                              CommonMark HTML blocks); its plain-corpus run is the "direction without markup" column.

Usage: build_rtl_variant.py   (writes the files above and prints their sizes)
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "corpus"
DOCS = ["full.md", "full-part3.md", "features/arabic.md"]
START = "### إشعار للعملاء"
END = "تذكّر أن الأسعار في خطة أردلي الثابتة"
WRAP = {
    "rtl-pandoc": ("::: {lang=ar dir=rtl}\n\n", "\n:::\n"),
    "rtl-html": ('<div dir="rtl" lang="ar">\n\n', "\n</div>\n"),
}


def main():
    for doc in DOCS:
        text = (ROOT / doc).read_text(encoding="utf-8")
        i = text.index(START)
        j = text.index("\n", text.index(END)) + 1
        for variant, (open_, close) in WRAP.items():
            out = ROOT / variant / doc
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(text[:i] + open_ + text[i:j] + close + text[j:], encoding="utf-8")
            print(f"{out.relative_to(ROOT)}: {len(out.read_bytes())} bytes")
    assert re.search(r"^lang: en-GB$", text, re.M)


if __name__ == "__main__":
    main()
