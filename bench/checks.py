#!/usr/bin/env python3
"""Quality gates of METHOD.md (subset) for one PDF against its source Markdown. Run 7, 2026-11-09.
Changelog with measured effects per tool: CHANGELOG.md.

Run 7 (the audit of run 6), before any timed run; details above syntax_leaks():
- callouts: judged when the source has any of the five GitHub alert kinds (run 6: only with a NOTE).
- page text (every gate that reads it: bookmarks, toc, callouts, sentinels, labels): invisible direction marks that
  pdftotext writes into right-to-left lines are dropped, as the Arabic text gates always did.
- syntax_leak: per marker; markers are footnote references, fenced-div fences and task-list boxes (new). Callout
  markers left this gate (the callouts gate judges them), as `[TOC]` never joined it (the toc gate judges it). Markers
  the source has inside code are subtracted (unit test: tests/test_syntax_leak.py).

Run 6 (the audit of run 4 findings 6 and 7, PDFium scope gap), written before the timed run:
- syntax_leak (new; changed in the run 7, above): the source's footnote references (`[^`), fenced-div fences
  (`:::`) and callout markers (`> [!`)
  must not be printed. Pass = pdftotext finds each marker no more often than the source has it inside code (fenced
  blocks and code spans). Judged for every config whose source has any of the three outside code.
- bookmarks: the outline depth is compared with the source's nesting, not its absolute heading levels: a heading's
  depth is 1 + the number of open headings above it with a lower level, so `#` then `###` is depth 1 then 2.
- <script>_text: a fourth extractor, PDFium (pypdfium2, Chrome's PDF engine); the gate needs >= 98 % word recall
  in each of pdftotext, PyMuPDF, PDFKit and PDFium.

Run 4 (the audit of run 3 findings 2 and 9), written while the timing ran, applied after it to every
output of every tool the same way:
- bookmarks: the PDF outline (PyMuPDF get_toc) against the ATX headings of the source (fenced code and front
  matter left out). Pass = same count, same level sequence, and >= 95 % of entries point at a page that holds the
  heading text (pdftotext). Titles are compared too and reported.
- tagged: pdfinfo "Tagged: yes", /StructTreeRoot and /MarkInfo /Marked in the catalog, /Lang in the catalog,
  and the H1-H6 structure elements (after /RoleMap) in tree order equal to the source heading levels. Reported apart:
  Table / TH / Figure counts, figures with /Alt or /ActualText, Formula count. (qpdf --json=2 object graph.)
  veraPDF UA-1 / UA-2 runs apart (tools/verapdf_ua.py) and is reported, not gated.
- math: also needs a laid-out fraction (finding 9). On the pages with formulas, a horizontal bar (a vector drawing
  <= 1.6 pt high, 3-250 pt wide, not joined to a vertical rule) with ink (glyphs or drawings) within 14 pt above
  and below it, inside its width, no ink crossing its ends in that band, not inside a link area, and not inside the
  box of a text span that covers most of its width (underlines).
  Flat or linear maths has no such bar.

Run 3 (the audit of run 2 findings 1, 4, 5): one text-layer rule for Arabic and Devanagari.
- <script>_text: whole-section word recall >= 98 % in each of pdftotext, PyMuPDF and PDFKit (the rule the Arabic gate
  already had; the Devanagari gate was two pdftotext probes). Next to it, per extractor, a letter error rate:
  1 - difflib similarity of the script's letters in source order and in extraction order (spaces, harakat and tatweel
  ignored), and the same with every extracted line reversed. Low letter error with low word recall = letters right,
  spaces wrong; letter error low only when reversed = reversed text.
- <script>_page: what is drawn. arabic_direction (short lines right-aligned) as before; devanagari_page = Tesseract
  `hin` OCR word recall >= 90 % on the Devanagari pages and no dotted circle (U+25CC) in any extractor.
- cjk keeps its probes.
- mermaid: `fonts_checkable` is false when the labels are raster (found by OCR): pdffonts cannot see fonts in images.
- toc: list bullets (•◦▪) before an entry are ignored (Pandoc + WeasyPrint draws its --toc list with bullets), and an
  entry the extractor wraps over up to 3 lines is joined (changed after timing, check logic only; all outputs re-checked).


Usage: checks.py <source.md> <out.pdf>  -> prints one JSON object.
Gates are chosen from what the source contains; each is pass/fail with its values in `detail`.
Whether a capability gate (toc, callouts, header_footer) was configured for a tool is decided in summarise_local7.py,
not here: this script only measures.

Changes from the provisional run (the audit of run 1):
- fonts_noto: every font in pdffonts is a Noto face or a math font (MATH_FONT); Type 3 faces are counted and flagged.
- longtable: also needs 0 split rows.
- mermaid: OCR of each embedded image at its own resolution and at 2x, plus the 300 dpi page; vector/raster recorded.
- math: the math font or vector paths must be on the math page itself.
- arabic: text layer and page are separate. arabic_text = whole-paragraph word recall >= 98 % in each of
  three extractors (poppler pdftotext, PyMuPDF, macOS PDFKit). arabic_direction = paragraph direction on the page
  (short lines right-aligned); OCR (Tesseract ara, 300 dpi) recall and CER are reported, not gated.
  The visual check of the PNGs is recorded separately (results/<run>/arabic-visual.csv).
- toc: >= 95 % of headings listed with a page number, and the number checked against the page the heading is on.
Needs: poppler, PyMuPDF, tesseract (eng, ara), bench/.build/pdfkit-text (tools/pdfkit-text.swift).
"""
import collections
import difflib
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

import pymupdf
import pypdfium2 as pdfium

HERE = Path(__file__).resolve().parent
PDFKIT = HERE / ".build" / "pdfkit-text"
A4 = (595.28, 841.89)
MERMAID_LEAK = re.compile(r"^\s*(flowchart (LR|TD)|graph (LR|TD)|sequenceDiagram|participant |mindmap|requirementDiagram|C4Context|architecture-beta|timeline\s*$)|-->", re.M)
MATH_LEAK = re.compile(r"\\frac|\\sum|\\begin\{|\$\$|\\mathrm|\\sqrt|\\left")
MATH_FONT = re.compile(r"Math|KaTeX|CMMI|CMSY|CMEX|NewCM|STIX|LatinModern|LMRoman|Libertinus", re.I)
OK_FONT = re.compile(r"^Noto", re.I)  # plus the math fonts of MATH_FONT
SCRIPT_PROBES = {"cjk": ["月度能源账单", "エネルギー明細書", "에너지 명세서"]}
TEXT_RECALL_MIN = 0.98  # one threshold for both scripts (run 3)
HI_OCR_MIN = 0.90
SCRIPT_MARKER = {"arabic": "ZQ13-AR", "cjk": "ZQ14-CJK", "devanagari": "ZQ15-HI"}
AR_MARKS = re.compile("[ً-ٰٟـۖ-ۭ]")
AR_WORD = re.compile("[ء-يٮ-ۓۺ-ۿ]+")
HI_WORD = re.compile("[ऀ-ॿ]+")
CJK_CHAR = re.compile("[぀-ヿ㐀-鿿가-힯]")


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout


# Run 7 (dry run, 9 Nov): pdftotext writes invisible direction marks (U+200E/F, U+202A-E, U+2066-9) into
# right-to-left lines, e.g. around the colon of an Arabic heading, so an Arabic heading was «not on its page» although
# it is there. They are formatting, not text: every page-text comparison drops them, as the Arabic text gates always
# did (they keep Arabic letters only). Effect per tool: CHANGELOG.md. Test: tests/test_bidi_marks.py.
BIDI_MARKS = re.compile("[\u200e\u200f\u202a-\u202e\u2066-\u2069]")


def norm(s: str) -> str:
    s = BIDI_MARKS.sub("", unicodedata.normalize("NFKC", s)).replace("­", "")
    return re.sub(r"-\s*\n\s*", "-", s)


def squash(s: str) -> str:
    return re.sub(r"\s+", "", s)


def token_y(words, token):
    head, _, tail = token.partition("-")
    for i, w in enumerate(words):
        t = w[4].replace("­", "")
        if t.startswith(token):
            return w[1]
        if t in (head + "-", head) and i + 1 < len(words) and words[i + 1][4].startswith(tail):
            return w[1]
    return None


def ar_tokens(s):
    return AR_WORD.findall(AR_MARKS.sub("", unicodedata.normalize("NFKC", s)))


def hi_tokens(s):
    return HI_WORD.findall(unicodedata.normalize("NFC", s))


def letter_error(src_letters, out_text, letters_of):
    """1 - similarity of the script's letters (source order vs extraction order), as read and with every line reversed."""
    if not src_letters:
        return None, None
    fwd = letters_of(out_text)
    rev = letters_of("\n".join(ln[::-1] for ln in out_text.splitlines()))
    sim = lambda b: difflib.SequenceMatcher(None, src_letters, b, autojunk=False).ratio()
    return round(1 - sim(fwd), 3), round(1 - sim(rev), 3)


def ar_letters(s):
    return "".join(ar_tokens(s))


def hi_letters(s):
    return "".join(hi_tokens(s))


def text_layer(script, body, ex):
    """Word recall and letter error rate per extractor for one script; the <script>_text gate."""
    tok, let = (ar_tokens, ar_letters) if script == "arabic" else (hi_tokens, hi_letters)
    src_t, src_l = tok(body), let(body)
    out = {}
    for name, pt in ex.items():
        joined = "\n".join(pt)
        toks = tok(joined)
        cer, cer_rev = letter_error(src_l, joined, let)
        out[name] = {"word_recall": recall(src_t, toks), "word_recall_words_reversed": recall(src_t, [t[::-1] for t in toks]),
                     "letter_error": cer, "letter_error_lines_reversed": cer_rev}
    ok = all(out.get(k, {}).get("word_recall") is not None and out[k]["word_recall"] >= TEXT_RECALL_MIN
             for k in ("pdftotext", "pymupdf", "pdfkit", "pdfium"))
    return ok, {"source_words": len(src_t), "source_letters": len(src_l), "per_extractor": out}


def recall(src_tokens, out_tokens):
    if not src_tokens:
        return None
    a, b = collections.Counter(src_tokens), collections.Counter(out_tokens)
    return round(sum(min(n, b[t]) for t, n in a.items()) / sum(a.values()), 3)


def extractors(pdf_path, doc, pages):
    """Page texts from four extractors: poppler (logical order), PyMuPDF, PDFKit (Preview's framework), PDFium
    (Chrome's PDF engine, through pypdfium2)."""
    out = {"pdftotext": run("pdftotext", "-enc", "UTF-8", pdf_path, "-").split("\f")[:pages],
           "pymupdf": [p.get_text() for p in doc]}
    pdf = pdfium.PdfDocument(pdf_path)
    try:
        out["pdfium"] = [pdf[i].get_textpage().get_text_range() for i in range(len(pdf))]
    finally:
        pdf.close()
    if PDFKIT.exists():
        out["pdfkit"] = run(str(PDFKIT), pdf_path).split("\f")[:pages]
    return out


def ocr(pix, lang, psm="6"):
    with tempfile.NamedTemporaryFile(suffix=".png") as f:
        pix.save(f.name)
        return run("tesseract", f.name, "-", "-l", lang, "--psm", psm)


def arabic_direction(page):
    """Short Arabic lines (last lines of paragraphs, headings, cells at the block edge): right- or left-aligned."""
    chars, allx = [], []
    for b in page.get_text("rawdict")["blocks"]:
        for ln in b.get("lines", []):
            for sp in ln["spans"]:
                for ch in sp["chars"]:
                    x0, _, x1, _ = ch["bbox"]
                    if ch["c"].strip():
                        allx += [x0, x1]
                    if AR_WORD.match(ch["c"]) or ch["c"] == "�" or AR_MARKS.match(ch["c"]):
                        chars.append((round(ch["origin"][1] / 3), x0, x1))
    if not chars:
        return {"lines": 0}
    bx0, bx1 = min(allx), max(allx)
    lines = collections.defaultdict(list)
    for key, x0, x1 in chars:
        lines[key] += [x0, x1]
    right = left = full = 0
    for xs in lines.values():
        if len(xs) < 8:
            continue
        x0, x1 = min(xs), max(xs)
        if x1 - x0 > 0.9 * (bx1 - bx0):
            full += 1
        elif abs(bx1 - x1) < 6 and abs(x0 - bx0) >= 6:
            right += 1
        elif abs(x0 - bx0) < 6 and abs(bx1 - x1) >= 6:
            left += 1
    return {"lines": len(lines), "short_right_aligned": right, "short_left_aligned": left, "full_width": full,
            "direction": "rtl" if right > left else ("ltr" if left > right else "unclear")}


FENCE = re.compile(r"^(```|~~~).*?^\1[ \t]*$", re.S | re.M)


def source_headings(body):
    """(level, title) of every ATX heading outside fenced code, in order (the Markdown AST's heading list)."""
    b = FENCE.sub("", body)
    out = []
    for hashes, t in re.findall(r"^(#{1,6})[ \t]+(.+?)[ \t#]*$", b, re.M):
        t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
        t = re.sub(r"[*_`]", "", t)
        out.append((len(hashes), t.strip()))
    return out


def key_of(t):
    return squash(norm(t))[:20]


def nesting(levels):
    """Outline depth of each heading: 1 + the open headings above it with a lower level (skipped levels collapse)."""
    stack, out = [], []
    for lv in levels:
        while stack and stack[-1] >= lv:
            stack.pop()
        stack.append(lv)
        out.append(len(stack))
    return out


def bookmarks(doc, heads, flat_pages):
    toc = doc.get_toc(simple=False)
    lv_src, lv_pdf = nesting([lv for lv, _ in heads]), [e[0] for e in toc]
    titles = sum(1 for (_, a), e in zip(heads, toc) if key_of(a) == key_of(e[1]))
    target_ok = sum(1 for e in toc if 0 < e[2] <= len(flat_pages) and key_of(e[1]) and key_of(e[1]) in flat_pages[e[2] - 1])
    ok = bool(heads) and len(toc) == len(heads) and lv_pdf == lv_src and target_ok >= 0.95 * len(heads)
    return ok, {"source_headings": len(heads), "outline_entries": len(toc), "levels_match": lv_pdf == lv_src,
                "titles_match": titles, "targets_on_right_page": target_ok}


def qpdf_graph(pdf_path):
    j = json.loads(run("qpdf", "--json=2", "--json-key=qpdf", pdf_path) or "{}")
    objs = j.get("qpdf", [None, {}])[1]

    def get(v, depth=0):
        while isinstance(v, str) and re.fullmatch(r"\d+ \d+ R", v) and depth < 50:
            o = objs.get("obj:" + v)
            v = None if o is None else (o["value"] if "value" in o else o.get("stream", {}).get("dict"))
            depth += 1
        return v
    return objs, get


def strval(v):
    return v[2:] if isinstance(v, str) and v[:2] in ("u:", "b:") else v


def tagging(pdf_path, info, heads, body):
    objs, get = qpdf_graph(pdf_path)
    root = get(objs.get("trailer", {}).get("value", {}).get("/Root")) or {}
    st = get(root.get("/StructTreeRoot")) or {}
    mark = get(root.get("/MarkInfo")) or {}
    lang = strval(get(root.get("/Lang")))
    rolemap = get(st.get("/RoleMap")) or {}
    counts = collections.Counter()
    hseq, htitles, figs, figs_alt, seen = [], [], 0, 0, set()
    stack = [st.get("/K")] if st else []
    order = []
    while stack:
        k = stack.pop()
        if isinstance(k, list):
            stack.extend(reversed(k))
            continue
        if isinstance(k, str) and re.fullmatch(r"\d+ \d+ R", k):
            if k in seen:
                continue
            seen.add(k)
        e = get(k)
        if not isinstance(e, dict) or "/S" not in e:
            continue
        s = e["/S"]
        for _ in range(8):
            m = rolemap.get(s)
            if isinstance(m, str) and m.startswith("/") and m != s:
                s = m
            else:
                break
        counts[s] += 1
        order.append(s)
        if re.fullmatch(r"/H[1-6]", s):
            hseq.append(int(s[2]))
            htitles.append(strval(e.get("/T")) or "")
        if s == "/Figure":
            figs += 1
            figs_alt += 1 if ("/Alt" in e or "/ActualText" in e) else 0
        kids = e.get("/K")
        if kids is not None:
            stack.append(kids)
    tagged_yes = bool(re.search(r"Tagged:\s+yes", info))
    src_lv = [lv for lv, _ in heads]
    # A contents-list title that the tool adds as a heading (Typst's outline() and Pandoc --toc: /T "Contents") is not a
    # source heading; it is dropped before the comparison, for every tool, and counted.
    src_titles = {key_of(t) for _, t in heads}
    drop = [i for i, t in enumerate(htitles) if re.fullmatch(r"(Table of )?Contents", t or "", re.I) and key_of(t) not in src_titles]
    hseq = [h for i, h in enumerate(hseq) if i not in drop]
    prose = FENCE.sub("", body)
    src_tables = len(re.findall(r"^\|?[ \t]*:?-{3,}:?[ \t]*\|", prose, re.M))
    ok = tagged_yes and bool(st) and bool(lang) and hseq == src_lv and bool(src_lv)
    return ok, {"tagged_pdfinfo": tagged_yes, "struct_tree_root": bool(st), "marked": mark.get("/Marked") is True,
                "lang": lang, "headings_source": len(src_lv), "headings_tagged": len(hseq), "heading_levels_match": hseq == src_lv,
                "toc_title_headings_dropped": len(drop),
                "generic_H": counts.get("/H", 0), "tables_source": src_tables, "Table": counts.get("/Table", 0),
                "TH": counts.get("/TH", 0), "Figure": figs, "figures_with_alt": figs_alt,
                "mermaid_source": body.count("```mermaid"), "Formula": counts.get("/Formula", 0),
                "struct_elements": sum(counts.values())}


def fractions_laid_out(page):
    """Count fraction bars with ink above and below (laid-out maths); see the docstring."""
    ink = []  # text spans (a line of running text is one wide span, so it crosses the ends of an underline)
    for b in page.get_text("dict")["blocks"]:
        for ln in b.get("lines", []):
            for sp in ln["spans"]:
                if sp["text"].strip():
                    ink.append(pymupdf.Rect(sp["bbox"]))
    texts = list(ink)
    bars, verts = [], []
    for d in page.get_drawings():
        r = pymupdf.Rect(d["rect"])
        if r.width > 300 or r.height > 300:
            continue
        if r.height <= 1.6 and 3 <= r.width <= 250:
            bars.append(r)
        elif r.width <= 1.6 and r.height > 4:
            verts.append(r)
        else:
            ink.append(r)
    links = [pymupdf.Rect(lk["from"]) + (-2, -2, 2, 2) for lk in page.get_links()]
    seen, n = set(), 0
    for bar in bars:
        if any(lk.intersects(bar) for lk in links):  # a link underline, not a fraction bar
            continue
        # an underline or strike line: it lies inside the box of a text span that covers most of its width
        if any(t.y0 + 1 < bar.y0 and bar.y1 < t.y1 - 1 and min(t.x1, bar.x1) - max(t.x0, bar.x0) >= 0.5 * bar.width
               for t in texts):
            continue
        key = (round(bar.x0), round(bar.y0), round(bar.x1))
        if key in seen:
            continue
        seen.add(key)
        if any(v.y0 < bar.y1 + 2 and v.y1 > bar.y0 - 2 and (abs(v.x0 - bar.x0) < 2 or abs(v.x1 - bar.x1) < 2) for v in verts):
            continue
        x0, x1 = bar.x0 - 1.5, bar.x1 + 1.5
        others = [i for i in ink + bars if i != bar]
        above = [i for i in others if bar.y0 - 14 <= i.y1 <= bar.y0 + 0.8 and i.x0 >= x0 and i.x1 <= x1 and i.height > 1.6]
        below = [i for i in others if bar.y1 - 0.8 <= i.y0 <= bar.y1 + 14 and i.x0 >= x0 and i.x1 <= x1 and i.height > 1.6]
        cross = [i for i in others if i.y1 > bar.y0 - 14 and i.y0 < bar.y1 + 14 and (i.x0 < x0 < i.x1 or i.x0 < x1 < i.x1)]
        if above and below and not cross:
            n += 1
    return n


# Run 7 (the audit of run 6):
# - callouts: judged when the source has any of the five GitHub alert kinds (run 6: only when it had a NOTE).
# - syntax_leak: markers are footnote references, fenced-div fences and task-list boxes. Callout markers left this gate:
#   the callouts gate already judges them, and it is «not configured» where a config has no callout route, so they no
#   longer count twice or against configs that were never set up for callouts. `[TOC]` stays out for the same
#   reason: the toc gate fails when the marker is printed (detail toc.marker_printed).
ALERT_SRC = re.compile(r"^\s*>\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]", re.M)
TASK_SRC = re.compile(r"^\s*[-*+] \[[ xX]\] ", re.M)
LEAK_MARKERS = {"footnote": (lambda prose: "[^" in prose, ["[^"]),
                "fenced_div": (lambda prose: re.search(r"^:::", prose, re.M) is not None, [":::"]),
                "task_list": (lambda prose: TASK_SRC.search(prose) is not None, ["[ ]", "[x]", "[X]"])}


def syntax_leaks(body: str, raw: str):
    """Per marker the source uses outside code: how many times the PDF text prints it beyond the times the source has
    it inside code (fenced blocks and code spans), which a correct rendering prints. None when the source uses none."""
    code = "".join(m.group(0) for m in FENCE.finditer(body)) + "".join(re.findall(r"`[^`\n]+`", FENCE.sub("", body)))
    prose = re.sub(r"`[^`\n]+`", "", FENCE.sub("", body))
    asked = {k: pdf_ms for k, (used, pdf_ms) in LEAK_MARKERS.items() if used(prose)}
    if not asked:
        return None
    return {k: max(0, sum(raw.count(m) for m in ms) - sum(code.count(m) for m in ms)) for k, ms in asked.items()}


def main(src_path: str, pdf_path: str) -> dict:
    src = Path(src_path).read_text(encoding="utf-8")
    body = re.sub(r"^---\n.*?\n---\n", "", src, flags=re.S)
    res = {"source": Path(src_path).name, "pdf": pdf_path, "gates": {}, "detail": {}}
    g, d = res["gates"], res["detail"]
    if not Path(pdf_path).exists() or Path(pdf_path).stat().st_size == 0:
        res["failed"] = ["output_missing"]
        return res

    info = run("pdfinfo", pdf_path)
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    w, h = map(float, re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", info).groups())
    res.update(pages=pages, page_size=f"{w:.0f}x{h:.0f}", bytes=Path(pdf_path).stat().st_size)
    g["page_a4"] = abs(w - A4[0]) < 2 and abs(h - A4[1]) < 2

    # Fonts: embedded, Noto (or a math font), Type 3 flagged.
    rows = [ln for ln in run("pdffonts", pdf_path).splitlines()[2:] if ln.strip()]
    # Rows with no font object ("[none]") are default resources of form fields (e.g. Helvetica for a check box): no
    # page text is drawn with them, so they are listed apart and not judged (fix of the local run, after timing).
    form_only = [ln.split()[0] for ln in rows if ln.rstrip().endswith("[none]")]
    rows = [ln for ln in rows if not ln.rstrip().endswith("[none]")]
    not_emb = [ln.split()[0] for ln in rows if re.search(r"\s(no)\s+(yes|no)\s+(yes|no)\s+\d+\s+\d+\s*$", ln)]
    fams = sorted({re.sub(r"-Identity-[HV]$", "", ln.split()[0].split("+")[-1]) for ln in rows})
    res["fonts"] = fams
    other = [f for f in fams if not (OK_FONT.match(f) or MATH_FONT.search(f))]
    d["fonts"] = {"type3_faces": sum(1 for ln in rows if "Type 3" in ln), "faces": len(rows), "non_noto": other,
                  "form_field_defaults": form_only}
    g["fonts_embedded"] = not not_emb
    g["fonts_noto"] = not other
    if not_emb:
        d["fonts"]["not_embedded"] = not_emb

    doc = pymupdf.open(pdf_path)
    ex = extractors(pdf_path, doc, pages)
    page_texts = [norm(t) for t in ex["pdftotext"]]
    text = "\n".join(page_texts)
    flat = squash(text)

    want = sorted(set(re.findall(r"\b(ZQ\d+(?:-[A-Z]+)?|HDR-ALPHA|R\d{3}-(?:TOP|BOT))\b", body)))
    missing = [t for t in want if t not in flat and t.replace("-", "") not in flat]
    g["sentinels"] = not missing
    d["sentinels_found"] = f"{len(want) - len(missing)}/{len(want)}"
    if missing:
        d["sentinels_missing"] = missing[:10] + (["..."] if len(missing) > 10 else [])

    off = []
    for p in doc:
        for t in ("R156-BOT", "EX-090", "ZQ01-END"):
            for r in p.search_for(t):
                if not p.rect.contains(r):
                    off.append(f"{t}@p{p.number + 1}")
    g["content_on_page"] = not off
    if off:
        d["off_page"] = off

    if "```mermaid" in body:
        leak = MERMAID_LEAK.findall(text)
        labels = sorted(set(re.findall(r"Node[A-Z][a-z]+", body)))
        found = {lb: "text" for lb in labels if lb in flat}
        todo = [lb for lb in labels if lb not in found]
        n_images = 0
        for p in doc:
            if not todo:
                break
            imgs = p.get_images(full=True)
            n_images += len(imgs)
            if not imgs:
                continue
            passes = []
            for img in imgs:
                xref, iw = img[0], img[2]
                for r in p.get_image_rects(xref):
                    if r.width < 20:
                        continue
                    z = iw / r.width  # the image's own resolution (pixels per point)
                    for k in (1, 2):
                        passes.append((f"img{k}x", p.get_pixmap(matrix=pymupdf.Matrix(z * k, z * k), clip=r)))
            passes.append(("page300", p.get_pixmap(dpi=300)))
            for name, pix in passes:
                if not todo:
                    break
                words = re.findall(r"[A-Za-z]{3,}", ocr(pix, "eng", "11"))
                cands = words + [a + b for a, b in zip(words, words[1:])]
                for lb in list(todo):
                    best = max((difflib.SequenceMatcher(None, lb.lower(), t.lower()).ratio() for t in cands), default=0)
                    if best >= 0.8:
                        found[lb] = f"ocr-{name}~{best:.2f}"
                        todo.remove(lb)
        g["mermaid"] = not leak and not todo
        kinds = {"text" if v == "text" else "ocr" for v in found.values()}
        d["mermaid"] = {"labels": {lb: found.get(lb, "missing") for lb in labels}, "leak": len(leak),
                        "drawn_as": "vector (labels are text)" if kinds == {"text"} else ("raster (labels by OCR)" if kinds == {"ocr"} else "mixed"),
                        "fonts_checkable": kinds == {"text"}}

    prose = re.sub(r"^```(?!mermaid)[a-z]+\n.*?^```[ \t]*$", "", body, flags=re.S | re.M)
    if re.search(r"\$\$|\$[^$\s][^$]*\$", prose):
        leak = MATH_LEAK.findall(text)
        font, paths, mpage = [], 0, None
        for i, t in enumerate(page_texts):
            if "ZQ12-MATH" in squash(t) or "ZQ21-MATH" in squash(t):
                mpage = i
                font = sorted({f[3].split("+")[-1] for f in doc[i].get_fonts() if MATH_FONT.search(f[3])})
                paths = len(doc[i].get_drawings())
                break
        if mpage is None:  # no math marker in this file (full-part1): math fonts anywhere (fix of the local run, after timing)
            font = [f for f in res["fonts"] if MATH_FONT.search(f)]
        mpages = [i for i, t in enumerate(page_texts) if re.search(r"ZQ12-MATH|ZQ21-MATH", squash(t))]
        mpages = sorted(set(mpages + [i + 1 for i in mpages if i + 1 < pages])) or list(range(pages))
        fr = sum(fractions_laid_out(doc[i]) for i in mpages)
        g["math"] = not leak and (bool(font) or paths > 20) and fr > 0
        d["math"] = {"leak": len(leak), "math_page": None if mpage is None else mpage + 1, "math_fonts": font,
                     "paths_on_math_page": paths, "fractions_laid_out": fr, "fraction_pages": [i + 1 for i in mpages],
                     "frac_in_source": prose.count("\\frac")}

    # Arabic: text layer per extractor, and the page (direction, OCR).
    if SCRIPT_MARKER["arabic"] in body:
        src_ar = ar_tokens(body)
        ar_pages = [i for i, t in enumerate(page_texts) if "ZQ13-AR" in squash(t)]
        if not ar_pages:  # marker lost: every page that has Arabic letters in any extractor
            ar_pages = sorted({i for e in ex.values() for i, t in enumerate(e) if AR_WORD.search(t)})
        ar_pages = ar_pages[:1] + [i + 1 for i in ar_pages[:1] if i + 1 < pages and AR_WORD.search(ex["pymupdf"][i + 1] + ex["pdftotext"][i + 1])]
        g["arabic_text"], tl = text_layer("arabic", body, ex)
        rec = {k: v["word_recall"] for k, v in tl["per_extractor"].items()}
        dirs = [arabic_direction(doc[i]) for i in ar_pages]
        rtl = sum(x.get("short_right_aligned", 0) for x in dirs)
        ltr = sum(x.get("short_left_aligned", 0) for x in dirs)
        ocr_txt = "".join(ocr(doc[i].get_pixmap(dpi=300), "ara") for i in ar_pages)
        src_letters = "".join(src_ar)
        ocr_letters = "".join(ar_tokens(ocr_txt))
        cer = 1 - difflib.SequenceMatcher(None, src_letters, ocr_letters, autojunk=False).ratio() if src_letters else None
        g["arabic_direction"] = rtl > ltr
        d["arabic"] = {"word_recall": rec, "text_layer": tl, "source_words": len(src_ar), "pages": [i + 1 for i in ar_pages],
                       "short_lines_right_aligned": rtl, "short_lines_left_aligned": ltr,
                       "ocr_ara_word_recall": recall(src_ar, ar_tokens(ocr_txt)),
                       "ocr_ara_cer": None if cer is None else round(cer, 3),
                       "dotted_circle": flat.count("◌")}

    if SCRIPT_MARKER["devanagari"] in body:
        g["devanagari_text"], tl = text_layer("devanagari", body, ex)
        hi_pages = [i for i, t in enumerate(page_texts) if "ZQ15-HI" in squash(t)]
        if not hi_pages:
            hi_pages = sorted({i for e in ex.values() for i, t in enumerate(e) if HI_WORD.search(t)})[:1]
        hi_pages = hi_pages[:1] + [i + 1 for i in hi_pages[:1] if i + 1 < pages and HI_WORD.search(ex["pymupdf"][i + 1] + ex["pdftotext"][i + 1])]
        ocr_txt = "".join(ocr(doc[i].get_pixmap(dpi=300), "hin") for i in hi_pages)
        src_hi = hi_tokens(body)
        o_rec = recall(src_hi, hi_tokens(ocr_txt))
        o_cer = 1 - difflib.SequenceMatcher(None, hi_letters(body), hi_letters(ocr_txt), autojunk=False).ratio()
        dotted = sum("◌" in "".join(e) for e in ex.values())
        g["devanagari_page"] = o_rec is not None and o_rec >= HI_OCR_MIN and dotted == 0
        d["devanagari"] = {"text_layer": tl, "pages": [i + 1 for i in hi_pages], "ocr_hin_word_recall": o_rec,
                           "ocr_hin_letter_error": round(o_cer, 3), "extractors_with_dotted_circle": dotted}

    for script, probes in SCRIPT_PROBES.items():
        if SCRIPT_MARKER[script] not in body:
            continue
        hits = [pr for pr in probes if squash(unicodedata.normalize("NFKC", pr)) in flat]
        dotted = flat.count("◌")
        g[script] = len(hits) == len(probes) and dotted == 0
        rec = {name: recall(CJK_CHAR.findall(body), CJK_CHAR.findall("\n".join(pt))) for name, pt in ex.items()}
        d[script] = {"probes_found": len(hits), "of": len(probes), "dotted_circle": dotted, "recall_chars": rec}

    if "HDR-ALPHA" in body:
        rows, hdr_pages, bots = {}, {}, {}
        for p in doc:
            words = p.get_text("words")
            y = token_y(words, "HDR-ALPHA")
            if y is not None:
                hdr_pages[p.number] = y
            for i in range(1, 157):
                yt = token_y(words, f"R{i:03d}-TOP")
                if yt is not None:
                    rows.setdefault(i, (p.number, yt))
                if token_y(words, f"R{i:03d}-BOT") is not None:
                    bots.setdefault(i, p.number)
        tpages = sorted({pg for pg, _ in rows.values()})
        bad = []
        for pg in tpages[1:]:
            first_y = min(y for (p2, y) in rows.values() if p2 == pg)
            if pg not in hdr_pages or hdr_pages[pg] > first_y:
                bad.append(pg + 1)
        split = sum(1 for i, (pg, _) in rows.items() if bots.get(i, pg) != pg)
        g["longtable"] = len(tpages) >= 2 and not bad and split == 0 and g["content_on_page"]
        d["longtable"] = {"first_last_page": [tpages[0] + 1, tpages[-1] + 1] if tpages else [],
                          "pages_spanned": len(tpages), "continuation_pages_without_header": bad, "rows_split": split}

    if "[TOC]" in body:
        heads = [h.strip() for h in re.findall(r"^#{2,3} (.+)$", body, re.M)]
        first = page_texts[:4]
        lines = [(pi, squash(ln).lstrip("•◦▪‣∙·-*")) for pi, t in enumerate(first) for ln in t.splitlines()]
        listed = correct = 0
        flat_pages = [squash(t) for t in page_texts]
        for hd in heads:
            key = squash(hd)[:20]
            for i, (pi, ln) in enumerate(lines):
                if key and not ln.startswith(key) and key.startswith(ln) and ln:
                    # an entry wrapped by the extractor ("8." / "Runbook:" / "the monthly ... 21"): join up to 3 lines
                    for j in range(i + 1, min(i + 4, len(lines))):
                        ln += lines[j][1]
                        if ln.startswith(key) or not key.startswith(ln[:len(key)]):
                            break
                if not key or not ln.startswith(key):
                    continue
                m = re.search(r"(\d+)$", ln)
                if not m:
                    nxt = [x for _, x in lines[i + 1:i + 4] if x][:1]
                    m = re.fullmatch(r"[.…]*(\d+)", nxt[0]) if nxt else None
                if m:
                    listed += 1
                    n = int(m.group(1))
                    if 0 < n <= pages and flat_pages[n - 1].count(key) - (1 if n - 1 == pi else 0) >= 1:
                        correct += 1
                    break
        leak = "[TOC]" in text
        g["toc"] = not leak and correct >= 0.95 * len(heads)
        d["toc"] = {"marker_printed": leak, "headings": len(heads), "entries_with_page_number": listed,
                    "page_number_correct": correct, "outline_entries": len(doc.get_toc())}

    heads = source_headings(body)
    if heads:
        flat_pages = [squash(t) for t in page_texts]
        g["bookmarks"], d["bookmarks"] = bookmarks(doc, heads, flat_pages)
        g["tagged"], d["tagged"] = tagging(pdf_path, info, heads, body)

    if ALERT_SRC.search(body):
        leak = re.findall(r"\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]", text)
        want_c = re.findall(r"CALLOUT-[A-Z]+", body)
        g["callouts"] = not leak and all(c in flat for c in want_c) if want_c else not leak
        d["callouts"] = {"marker_printed": len(leak)}

    printed = syntax_leaks(body, "\n".join(ex["pdftotext"]))
    if printed is not None:
        g["syntax_leak"] = not any(printed.values())
        d["syntax_leak"] = printed

    if re.search(r"^page:\n\s+header:", src, re.M):
        no_head, no_num = [], []
        for p in doc:
            H = p.rect.height
            words = p.get_text("words")
            top = " ".join(w[4] for w in words if w[3] < 0.12 * H)
            bot = [w[4] for w in words if w[1] > 0.88 * H]
            if "handbook" not in top:
                no_head.append(p.number + 1)
            if str(p.number + 1) not in bot:
                no_num.append(p.number + 1)
        g["header_footer"] = not no_head and not no_num
        d["header_footer"] = {"pages_without_header": len(no_head), "pages_without_number": len(no_num)}

    res["failed"] = [k for k, v in g.items() if not v]
    return res


if __name__ == "__main__":
    print(json.dumps(main(sys.argv[1], sys.argv[2]), ensure_ascii=False))
