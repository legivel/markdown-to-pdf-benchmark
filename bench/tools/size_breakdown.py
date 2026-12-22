#!/usr/bin/env python3
"""Per-PDF size breakdown for the benchmark (run 7, read-only on outputs).

For each PDF:
  size_bytes        the file as the tool wrote it
  objstm            1 if the file uses object streams (/ObjStm), else 0
  size_objstm_bytes the same file rewritten by qpdf with object streams generated
                    (--object-streams=generate, streams recompressed at level 9):
                    a lower bound a writer gets without changing any content
  fonts/images/content/struct/annots/meta/other_bytes
                    stored bytes per role, measured on a normalised copy
                    (qpdf --object-streams=disable, so every object is stored on its own);
                    shares of that copy, not of the original file

Roles: fonts = font dicts, descriptors, font programs, ToUnicode, CIDToGIDMap, CIDSet;
images = image XObjects and soft masks; content = page content streams and form XObjects;
struct = structure tree (StructTreeRoot, StructElem, ParentTree, number-tree nodes, ClassMap,
RoleMap, namespaces); annots = annotations, outlines, destinations; meta = XMP and Info.

Usage: size_breakdown.py OUT.csv PDF [PDF ...]   (needs qpdf on PATH and PyMuPDF)
"""
import csv
import os
import re
import subprocess
import sys
import tempfile

import fitz  # PyMuPDF

REF = re.compile(r"(\d+) 0 R")


def qpdf(src, dst, *opts):
    subprocess.run(["qpdf", *opts, src, dst], check=False,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return os.path.getsize(dst) if os.path.exists(dst) else None


def stored_size(doc, x):
    obj = doc.xref_object(x, compressed=True) or ""
    n = len(obj.encode("latin-1", "replace")) + 20
    if doc.xref_is_stream(x):
        try:
            n += len(doc.xref_stream_raw(x) or b"")
        except Exception:
            pass
    return n


def refs(text):
    return [int(m) for m in REF.findall(text)]


def classify(path):
    doc = fitz.open(path)
    n = doc.xref_length()
    texts = {}
    for x in range(1, n):
        try:
            texts[x] = doc.xref_object(x, compressed=True) or ""
        except Exception:
            texts[x] = ""
    role = {}

    def mark(x, r, follow=False):
        if x in role or x not in texts:
            return
        role[x] = r
        if follow:
            for y in refs(texts[x]):
                if y in texts and y not in role and "/Type/Page" not in texts[y].replace(" ", ""):
                    mark(y, r, follow)

    for x, t in texts.items():
        c = t.replace(" ", "").replace("\n", "")
        if "/Type/StructTreeRoot" in c or "/Type/StructElem" in c or (
                "/S/" in c and "/P" in c and ("/K" in c or "/Pg" in c)):
            role[x] = "struct"
        elif "/Type/Font" in c or "/Type/FontDescriptor" in c:
            mark(x, "fonts", follow=True)
        elif "/Subtype/Image" in c:
            mark(x, "images", follow=True)
        elif "/Type/Metadata" in c:
            role[x] = "meta"
        elif "/Type/Annot" in c or "/Subtype/Link" in c or "/Type/Outlines" in c:
            role[x] = "annots"
    # structure tree helpers: ParentTree, namespaces, role and class maps reachable from the root
    for x, t in list(texts.items()):
        c = t.replace(" ", "").replace("\n", "")
        if "/Type/StructTreeRoot" in c:
            for key in ("ParentTree", "ClassMap", "RoleMap", "Namespaces", "IDTree"):
                v = doc.xref_get_key(x, key)
                if v[0] == "xref":
                    mark(int(v[1].split()[0]), "struct", follow=True)
        if "/Type/Catalog" in c:
            for key in ("Outlines", "Dests", "Names"):
                v = doc.xref_get_key(x, key)
                if v[0] == "xref":
                    mark(int(v[1].split()[0]), "annots", follow=True)
            v = doc.xref_get_key(x, "Metadata")
            if v[0] == "xref":
                role[int(v[1].split()[0])] = "meta"
    for page in doc:
        for cx in page.get_contents():
            role.setdefault(cx, "content")
    for x, t in texts.items():
        c = t.replace(" ", "")
        if "/Subtype/Form" in c:
            role.setdefault(x, "content")
    info = doc.pdf_trailer()
    m = re.search(r"/Info (\d+) 0 R", info or "")
    if m:
        role.setdefault(int(m.group(1)), "meta")
    out = {k: 0 for k in ("fonts", "images", "content", "struct", "annots", "meta", "other")}
    for x in texts:
        out[role.get(x, "other")] += stored_size(doc, x)
    doc.close()
    return out


def main():
    out_csv, pdfs = sys.argv[1], sys.argv[2:]
    rows = []
    with tempfile.TemporaryDirectory() as td:
        for p in pdfs:
            size = os.path.getsize(p)
            with open(p, "rb") as f:
                objstm = 1 if b"/ObjStm" in f.read() else 0
            norm = os.path.join(td, "norm.pdf")
            gen = os.path.join(td, "gen.pdf")
            for f in (norm, gen):
                if os.path.exists(f):
                    os.remove(f)
            qpdf(p, norm, "--object-streams=disable")
            size_gen = qpdf(p, gen, "--object-streams=generate", "--recompress-flate",
                            "--compression-level=9")
            parts = classify(norm if os.path.exists(norm) else p)
            parts_total = sum(parts.values()) or 1
            row = {"pdf": p, "size_bytes": size, "objstm": objstm,
                   "size_objstm_bytes": size_gen or "",
                   "normalised_bytes": parts_total}
            for k, v in parts.items():
                row[k + "_bytes"] = v
            rows.append(row)
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
