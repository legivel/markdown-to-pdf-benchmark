#!/usr/bin/env python3
"""Accessible corpus variant (run 7, the audit of run 6). The plain corpus is not changed.

The run 6 found that the corpus itself breaks the accessibility rules every UA option checks: no document title,
no alternative text for the 8 Mermaid diagrams, and three feature files that skip from heading level 1 to 3. This
variant removes those gaps with each route's documented syntax, so that a tool's PDF/UA result reflects the tool:

- **Title:** `title:` in the front matter of every file (Pandoc's documented metadata key; legivel reads it; the
  Chrome best-effort route writes it into the HTML <title>). The html form also carries md-to-pdf's documented
  front-matter option for the same text, `document_title:`.
- **Headings:** in the Arabic, Devanagari and CJK feature files, the notice headings go from level 3 to level 2. The
  text is unchanged.
- **Diagrams:** each Mermaid block gets a short title and a description of what it shows, in two documented forms:
  - corpus/a11y/<doc>.md        Mermaid's own accessibility syntax, `accTitle:` and `accDescr:` as the first lines of
                                the diagram (mermaid.js.org, "Accessibility Options"). Read by legivel and the
                                browser routes, which render Mermaid themselves. Mermaid 12.3 accepts these lines
                                in 6 of the 8 diagram types: a mindmap rejects them and a timeline ignores them, so
                                those two diagrams carry none in this form.
  - corpus/a11y-pandoc/<doc>.md the same text as mermaid-filter's documented `caption` attribute on the code block,
                                which the filter writes as the image's alternative text (and as a visible caption).
                                Read by the Pandoc + Typst and Pandoc + WeasyPrint routes.
- **Formulas:** unchanged. Markdown has no syntax for a formula's alternative text, so the variant cannot supply one;
  whether formulas stay in the UA comparison is a decision for the method (they stay: CHANGELOG.md). With
  `--no-formulas`, a second pair of folders (`a11y-noformula`, `a11y-pandoc-noformula`) drops display formulas and
  replaces inline formulas by their TeX source in code spans.

Usage: build_a11y_variant.py [--no-formulas]   (writes the folders above and prints what changed per file)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "corpus"
DOCS = ["full.md", "common.md", "full-part1.md", "full-part2.md", "full-part3.md"] + [
    f"features/{n}.md" for n in ("arabic", "callouts", "cjk", "devanagari", "header-footer", "longtable", "math",
                                  "mermaid", "toc")]
LEVEL3_NOTICES = {"features/arabic.md", "features/cjk.md", "features/devanagari.md"}

# One entry per diagram (corpus/features/mermaid.md and full.md hold the same 8; the parts hold some), found by a
# string unique to its source.
KEYS = ["NodeKestrel", "NodeMerlin", "NodeHeron", "NodeWren", "Smart meter rollout", "Issuing a monthly statement",
        "architecture-beta", "requirementDiagram"]
DIAGRAMS = [
    ("Monthly statement run",
     "Meter reads go to a check for the period. With a read the statement is built; without one the read is "
     "estimated from the profile first. Statements are issued on the 3rd; some are held for a check at the "
     "exceptions desk."),
    ("Handling a switch request",
     "The account and meter are checked against the national record, and mismatches go back to metering. A request "
     "inside the 14-day cooling-off window waits until day 15. A balance over 500 pounds and older than 28 days "
     "raises an objection, withdrawn if the customer agrees a payment plan, otherwise the switch stops. Every switch "
     "that goes ahead asks for a closing read and ends with a final statement within six weeks."),
    ("Direct debit collection on 17 March",
     "Billing sends the collection file to Payments, which presents it to the bank and returns a run reference. "
     "Billing asks for the run status every working day. A paid account is marked paid and the receipt appears on "
     "the next statement; a returned payment is posted to the account and the customer is told of a second attempt "
     "on 31 March."),
    ("What a domestic account holds",
     "A domestic account has four branches: the supply point (meter, address, connection date, read method), billing "
     "(the Fixed 24 and Flex tariffs and the statement history), payment (direct debit, card on the portal, balance "
     "carried forward) and contact (portal login, statements by email, complaints, engineer visits)."),
    ("Smart meter rollout, 2023 to 2027",
     "Phase 1, 2023 to 2025: the first region opened and 612,700 homes were fitted. Phase 2, 2026: all three regions "
     "run, 23,100 homes were fitted in March and remote reads reach 98.4 per cent. Phase 3, 2027: 11,130 business "
     "sites are left to fit and the last region closes in December."),
    ("Systems that issue a monthly statement",
     "The billing platform receives monthly readings from the meter data service, queues each account and orders "
     "the statement from the document service, which files it in the archive. The customer opens the statement on "
     "the portal. Billing asks the payment provider to collect the direct debit."),
    ("Where the monthly billing run executes",
     "Requests pass the content network and the load balancer to the billing service, which feeds the job queue "
     "and the document service. Finished documents go to the archive, which also receives data from the meter data "
     "store."),
    ("Requirements for statement accuracy",
     "The top requirement is that every statement bills the meter reading for the period. Two functional "
     "requirements refine it: a statement built on an estimate says so on page one, and a reissued statement records "
     "the reason and the original. A performance requirement asks for the quarterly return to be signed off four "
     "days early. Two test suites verify them."),
]

FENCE = re.compile(r"^```mermaid\n(.*?)^```\n", re.S | re.M)
FRONT = re.compile(r"\A---\n(.*?)\n---\n", re.S)
H1 = re.compile(r"^# (.+)$", re.M)


def add_title(text, md_to_pdf_key=False):
    """`title:` for Pandoc, legivel and the Chrome route; the html form also carries md-to-pdf's documented
    front-matter key for the same title (`document_title`, md-to-pdf README «Options»)."""
    title = H1.search(text).group(1).strip()
    m = FRONT.match(text)
    esc = title.replace('"', '\\"')
    keys = f"title: \"{esc}\"\n" + (f"document_title: \"{esc}\"\n" if md_to_pdf_key else "")
    if m:
        return f"---\n{keys}{m.group(1)}\n---\n" + text[m.end():]
    return f"---\n{keys}---\n\n" + text


# Mermaid 12.3 rejects accTitle/accDescr in a mindmap (parsed as a second root) and ignores them in a timeline
# (probe, 9 Nov). Those two blocks stay unchanged in the html form; the Pandoc caption form covers all 8.
NO_ACC = {"NodeWren", "Smart meter rollout"}


def html_form(i, body):
    if KEYS[i] in NO_ACC:
        return f"```mermaid\n{body}```\n"
    t, d = DIAGRAMS[i]
    first, rest = body.split("\n", 1)
    return f"```mermaid\n{first}\n  accTitle: {t}\n  accDescr: {d}\n{rest}```\n"


def pandoc_form(i, body):
    t, d = DIAGRAMS[i]
    cap = f"{t}. {d}".replace('"', "'")
    return f"```{{.mermaid caption=\"{cap}\"}}\n{body}```\n"


def drop_formulas(text):
    text = re.sub(r"^\$\$.*?\$\$\s*$\n?", "", text, flags=re.S | re.M)
    return re.sub(r"(?<![\\$])\$([^$\n]+?)\$", lambda m: "`" + m.group(1) + "`", text)


def build(doc, text, form):
    out = add_title(text, md_to_pdf_key=form is html_form)
    if doc in LEVEL3_NOTICES:
        out = re.sub(r"^### ", "## ", out, flags=re.M)
    def sub(m):
        hits = [i for i, k in enumerate(KEYS) if k in m.group(1)]
        assert len(hits) == 1, (doc, m.group(1)[:60])
        return form(hits[0], m.group(1))
    return FENCE.sub(sub, out)


def main():
    noformula = "--no-formulas" in sys.argv
    for doc in DOCS:
        src = (ROOT / doc).read_text(encoding="utf-8")
        for folder, form in (("a11y", html_form), ("a11y-pandoc", pandoc_form)):
            out = build(doc, src, form)
            if noformula:
                folder += "-noformula"; out = drop_formulas(out)
            dest = ROOT / folder / doc
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(out, encoding="utf-8")
        print(doc, "->", dest.parent.parent.name if doc.startswith("features/") else dest.parent.name, len(out))


if __name__ == "__main__":
    main()
