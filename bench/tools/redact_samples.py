#!/usr/bin/env python3
"""Redact the sample PDFs before they are published, every tool alike.

Run-7 version (the audit of run 7: the earlier rewrite changed file sizes, which the size table reports):
- Every byte of the tool's file is kept except the identifying values, which are overwritten IN PLACE with a
  same-length replacement: a PDF literal string `( … )` in the uncompressed file that holds local data (a temporary
  file name, a localhost URL, a path, the headless browser's user agent) gets a neutral text padded with spaces to
  its own length. File size, cross-reference offsets, page content and structure stay byte-identical, so sizes,
  pages and veraPDF results cannot change.
- Replacement texts: a title becomes the source document's title (cut or padded to fit); any other string becomes
  «Chrome» (Chrome's and md-to-pdf's Creator is the browser user agent).
- Tool names and versions in Creator and Producer (legivel, Typst, WeasyPrint, Skia/PDF) are not identifying and stay:
  they tell a reader which tool made the sample.
- A file without local data is copied unchanged. A leak inside a compressed stream cannot be patched this way; the
  tool then reports the file and copies nothing (none in run 7: all 144 files with local data are Chrome and
  md-to-pdf, whose Info dictionary is uncompressed).

Checks: `scan` (local data left), `compare` (veraPDF rows of copies against originals), `pixels` (every page).

Usage:
  redact_samples.py redact <outputs-dir> <dest-dir> <corpus-dir>
  redact_samples.py scan <dir>                      (exit 1 on any hit)
  redact_samples.py compare <original.csv> <copy.csv>   (verapdf_ua.py CSVs; exit 1 on any difference)
  redact_samples.py pixels <outputs-dir> <dest-dir>       (every page; exit 1 on any difference)
"""
import csv
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import pymupdf

LOCAL = re.compile(
    r"(/Users/|/private/|/var/folders|/tmp/|/home/|localhost|127\.0\.0\.1|\[::1\]|file://|HeadlessChrome|Mozilla/5"
    r"|md-chrome-|tmp\.[A-Za-z0-9]{6,}|\bdoc\.(md|html)\b|\b" + re.escape(Path.home().name) + r"\b)")


def source_title(md: Path) -> str:
    text = md.read_text(encoding="utf-8")
    fm = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if fm:
        m = re.search(r"^title:\s*[\"']?(.+?)[\"']?\s*$", fm.group(1), re.M)
        if m:
            return m.group(1)
    m = re.search(r"^#\s+(.+?)\s*#*\s*$", text, re.M)
    return m.group(1) if m else md.stem


def source_of(pdf: Path, corpus: Path) -> Path | None:
    stem = pdf.stem
    if "-a11y-" in stem:
        doc = stem.split("-a11y-", 1)[1]
        sub = "a11y"
    else:
        sub = ""
        m = re.search(r"-(rtl-full-part\d|rtl-full|full-part\d|full|common-nofootnotes|common|rtl-feature-[a-z-]+|feature-[a-z-]+)$", stem)
        if not m:
            return None
        doc = m.group(1)
    doc = doc.removeprefix("rtl-")
    name = doc.removeprefix("feature-")
    for cand in ([corpus / sub / f"{doc}.md", corpus / sub / "features" / f"{name}.md"] if sub else []) + [
            corpus / f"{doc}.md", corpus / "features" / f"{name}.md", corpus / "candidates" / f"{doc}.md"]:
        if cand.exists():
            return cand
    return None


def literal_strings(b: bytes):
    """(start, end) of every PDF literal string in the raw bytes, parentheses balanced, backslash escapes honoured.
    Only top-level, uncompressed text is seen; that is where the Info dictionary of Chrome and md-to-pdf lives."""
    i, n = 0, len(b)
    while i < n:
        if b[i] == 0x28:  # (
            depth, j = 1, i + 1
            while j < n and depth:
                c = b[j]
                if c == 0x5C:
                    j += 2
                    continue
                depth += (c == 0x28) - (c == 0x29)
                j += 1
            yield i + 1, j - 1
            i = j
        elif b[i:i + 6] == b"stream":  # skip stream data: compressed bytes may contain parentheses
            k = b.find(b"endstream", i + 6)
            i = k + 9 if k >= 0 else n
        else:
            i += 1


def fit(text: str, length: int) -> bytes:
    raw = text.encode("latin-1", "replace").replace(b"\\", b"/").replace(b"(", b"[").replace(b")", b"]")
    return raw[:length].ljust(length, b" ")


def redact(src: Path, dst: Path, corpus: Path) -> dict:
    dst.parent.mkdir(parents=True, exist_ok=True)
    b = bytearray(src.read_bytes())
    old_title = (pymupdf.open(src).metadata or {}).get("title") or ""
    patched, title_after = 0, old_title
    for s, e in list(literal_strings(bytes(b))):
        val = bytes(b[s:e]).decode("latin-1")
        if not LOCAL.search(val):
            continue
        is_title = bytes(b[max(0, s - 10):s]).rstrip(b" (").endswith(b"/Title")
        if is_title:
            md = source_of(src, corpus)
            new = source_title(md) if md else "Benchmark sample"
            title_after = new
        else:
            new = "Chrome"
        b[s:e] = fit(new, e - s)
        patched += 1
    data = bytes(b)
    left = LOCAL.search(data.decode("latin-1"))
    if left:
        return {"file": str(src), "title_before": old_title, "title_after": "", "strings_patched": patched,
                "bytes_before": src.stat().st_size, "bytes_after": "", "size_ok": False, "copied": False}
    dst.write_bytes(data)
    return {"file": str(src), "title_before": old_title, "title_after": title_after.strip(), "strings_patched": patched,
            "bytes_before": src.stat().st_size, "bytes_after": len(data), "size_ok": len(data) == src.stat().st_size,
            "copied": True}


def scan(root: Path) -> list[tuple[str, str]]:
    hits = []
    with tempfile.TemporaryDirectory() as td:
        for p in sorted(root.rglob("*.pdf")):
            q = Path(td) / "q.pdf"
            subprocess.run(["qpdf", "--qdf", "--object-streams=disable", str(p), str(q)],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            data = (q if q.exists() else p).read_bytes().decode("latin-1")
            meta = pymupdf.open(p).metadata or {}
            for v in [data, *map(str, meta.values())]:
                for m in LOCAL.finditer(v):
                    hits.append((str(p), m.group(0)))
    return hits


def compare(a: Path, b: Path) -> list[str]:
    def load(f):
        # compliance, claims, failed rule count and check count, and the failed rule set (order ignored)
        return {(r["tool"], r["config"], r["doc"], r["flavour"]): (r["compliant"], r["claims"], r["failed_rules"],
                r["failed_checks"], " ".join(sorted(r["rules"].split()))) for r in csv.DictReader(open(f))}
    ra, rb = load(a), load(b)
    diffs = [f"{k}: {ra.get(k)} -> {rb.get(k)}" for k in sorted(set(ra) | set(rb)) if ra.get(k) != rb.get(k)]
    return diffs


def main():
    cmd = sys.argv[1]
    if cmd == "redact":
        outs, dest, corpus = map(Path, sys.argv[2:5])
        rows = [redact(p, dest / p.relative_to(outs), corpus) for p in sorted(outs.glob("*/*.pdf"))]
        with open(dest / "redaction-log.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["file", "title_before", "title_after", "strings_patched", "bytes_before",
                                              "bytes_after", "size_ok", "copied"])
            w.writeheader()
            w.writerows(rows)
        bad = [r["file"] for r in rows if not r["size_ok"]]
        print(len(rows), "files;", sum(1 for r in rows if r["strings_patched"]), "patched;",
              sum(r["strings_patched"] for r in rows), "strings;", sum(r["title_before"] != r["title_after"] for r in rows),
              "titles replaced;", len(rows) - len(bad), "of", len(rows), "byte-for-byte the original size")
        for f in bad[:20]:
            print("NOT COPIED (local data left in a compressed stream)", f)
    elif cmd == "pixels":
        # every page of every copy against its original at 50 dpi (pdftoppm), exact pixel compare (ImageMagick AE)
        outs, dest = Path(sys.argv[2]), Path(sys.argv[3])
        pages = diff = 0
        with tempfile.TemporaryDirectory() as td:
            for p in sorted(outs.glob("*/*.pdf")):
                q = dest / p.relative_to(outs)
                for tag, f in (("a", p), ("b", q)):
                    subprocess.run(["pdftoppm", "-r", "50", "-png", str(f), f"{td}/{tag}"], stderr=subprocess.DEVNULL)
                for pa in sorted(Path(td).glob("a-*.png")):
                    pb = Path(td) / ("b" + pa.name[1:])
                    ae = subprocess.run(["magick", "compare", "-metric", "AE", str(pa), str(pb), "null:"],
                                        capture_output=True, text=True).stderr.split()[0] if pb.exists() else "missing"
                    pages += 1
                    if ae != "0":
                        diff += 1
                        print("PIXELS DIFFER", q, pa.name, ae)
                for f in Path(td).glob("*.png"):
                    f.unlink()
        print(pages, "pages compared;", diff, "differ")
        sys.exit(1 if diff else 0)
    elif cmd == "scan":
        hits = scan(Path(sys.argv[2]))
        for h in hits[:50]:
            print(*h, sep="\t")
        print(len(hits), "hits")
        sys.exit(1 if hits else 0)
    elif cmd == "compare":
        diffs = compare(Path(sys.argv[2]), Path(sys.argv[3]))
        print("\n".join(diffs) or "no differences")
        sys.exit(1 if diffs else 0)


if __name__ == "__main__":
    main()
