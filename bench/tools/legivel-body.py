#!/usr/bin/env python3
"""JSON body of one legivel render request: the Markdown with a fresh nonce appended as an HTML comment (so no
cache can answer a repeat of the whole document) and the page setup of METHOD.md

Usage: legivel-body.py [--deep | --cache fixed|nonce] [--tagged | --untagged] [--archive] <in.md> <body.json>
  --deep (cache test of the run 3, kept to re-time its mermaid.md pair): the same fresh nonce also goes inside
         every Mermaid and math block as a no-op (a `%%` Mermaid comment, a `%` TeX comment, trailing empty groups
         in inline math). Pixel-identical to the plain request.
  --cache fixed|nonce (run 4, the audit of run 3 finding 3): a VISIBLE 8-digit label inside every
         Mermaid diagram and every formula. `fixed` writes the same label (27182818) on every request; `nonce`
         writes a fresh 8-digit number on every request (same length, same character class). Placement:
         - Mermaid: after the first `NodeXxx` word of the fence; else at the end of its `title` line; else at the end
           of its first `text:` line (one per diagram, inside a node, participant, root, title or requirement text).
         - Display math ($$ … $$): `\\quad\\text{<label>}` before the closing $$.
         - Inline math ($ … $): `\\;<label>` (a number) before the closing $.
         Both configs keep the end-of-document nonce, so the whole document never repeats; only the blocks differ
         (fixed: the same block text on every request; nonce: new block text on every request).
  --tagged (run 4, finding 2): features.accessible = true, legivel's documented tagging option
         (docs: "Accessible PDFs"). The document language comes from the corpus front matter
         (`language: en-GB`), as the docs describe.
  --untagged (run 6): features.accessible = false. legivel tags every
         PDF by default, so `default` is the tagged route and `untagged` measures what tagging costs.
  --archive (run 6, untimed): features.archive = true, legivel's documented PDF/A-4 option, for veraPDF.
"""
import json
import re
import sys
import uuid

FIXED = "27182818"


def deep(md: str, n: str) -> str:
    md = re.sub(r"(```mermaid\n[^\n]*\n)", lambda m: m.group(1) + f"%% bench-nonce {n}\n", md)
    return _prose(md, lambda s: _math_noop(s, n))


def _prose(md, fn):
    """Apply fn to the prose only: fenced code blocks (shell and other code use $) are left alone."""
    out, pos = [], 0
    for m in re.finditer(r"^```.*?^```[ \t]*$", md, flags=re.S | re.M):
        out.append(fn(md[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(fn(md[pos:]))
    return "".join(out)


INLINE = r"(?<![$\\])\$(?=[^\s$])([^$\n]+?)(?<=\S)\$(?!\$)"


def _math_noop(s: str, n: str) -> str:
    s = re.sub(r"\$\$(.+?)\$\$", lambda m: "$$" + m.group(1) + f"% bench-nonce {n} $$", s, flags=re.S)
    bits = "".join("{{}}" if (int(n.replace("-", "")[:8], 16) >> i) & 1 else "{}" for i in range(32))
    return re.sub(INLINE, lambda m: "$" + m.group(1) + bits + "$", s)


def visible(md: str, label: str) -> str:
    def mermaid(m):
        block = m.group(2)
        for pat, rep in ((r"(Node[A-Z][a-z]+)", r"\1 " + label), (r"^(\s*title [^\n]*)$", r"\1 " + label),
                         (r"^(\s*text: [^\n]*)$", r"\1 " + label)):
            new, k = re.subn(pat, rep, block, count=1, flags=re.M)
            if k:
                return m.group(1) + new + m.group(3)
        return m.group(0)
    md = re.sub(r"(```mermaid\n)(.*?)(\n```)", mermaid, md, flags=re.S)

    def math(s):
        s = re.sub(r"\$\$(.+?)\$\$", lambda m: "$$" + m.group(1).rstrip() + f" \\quad\\text{{{label}}} $$", s, flags=re.S)
        return re.sub(INLINE, lambda m: "$" + m.group(1) + f"\\;{label}$", s)
    return _prose(md, math)


args = sys.argv[1:]
mode, tagged, untagged, archive = None, False, False, False
while args and args[0].startswith("--"):
    a = args.pop(0)
    if a == "--deep":
        mode = "deep"
    elif a == "--cache":
        mode = "cache-" + args.pop(0)
    elif a == "--tagged":
        tagged = True
    elif a == "--untagged":
        untagged = True
    elif a == "--archive":
        archive = True
nonce = str(uuid.uuid4())
md = open(args[0], encoding="utf-8").read()
if mode == "deep":
    md = deep(md, nonce)
elif mode == "cache-fixed":
    md = visible(md, FIXED)
elif mode == "cache-nonce":
    md = visible(md, f"{uuid.uuid4().int % 10**8:08d}")
md += "\n<!-- bench-nonce: %s -->\n" % nonce
body = {"markdown": md, "page": {"size": "A4", "margin": "20mm"}}
features = {}
if tagged:
    features["accessible"] = True
if untagged:
    features["accessible"] = False
if archive:
    features["archive"] = True
if features:
    body["features"] = features
json.dump(body, open(args[1], "w"))
