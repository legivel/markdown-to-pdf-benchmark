#!/usr/bin/env python3
"""Build corpus/full.md, common.md, full-part*.md and features/*.md from corpus/src/full.src.md.

The source marks parts (<!-- part:NAME -->), feature blocks (<!-- feature:F --> ... <!-- /feature -->)
and the contents request (<!-- toc --> ... <!-- /toc -->). Every marker line is removed from the output.
The long table is generated here (deterministic) and replaces @@LONGTABLE@@.
"""
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "corpus"
SRC = ROOT / "src" / "full.src.md"

# Parts per file for plans that cap pages (legivel Free: 20 pages). Each part file must stay under 20 pages.
PART_FILES = {
    "full-part1.md": ["front", "report", "statement", "switch", "debit", "account"],
    "full-part2.md": ["rollout", "adr", "runbook", "filing", "requirements", "exceptions", "faq"],
    "full-part3.md": ["glossary", "longtable", "math", "arabic", "cjk", "devanagari", "end"],
}

REGIONS = ["North", "Pennine", "Coastal"]
NOTES = [
    "crew of three, two access refusals rebooked for the following week, one meter board replaced",
    "all visits completed, signal checked on every meter before the crew left the site",
    "one site needed a full board change and took two slots, the rest went to plan",
    "rain on two days, remote signal weak in the valley streets, readings confirmed by hand",
    "new crew lead on site, every installation checked by the regional supervisor",
    "three business sites fitted on the Saturday by agreement with the occupiers",
    "old meter stock from before 2004 on one street, all boards replaced",
    "two homes had no access after two booked visits and were returned to the booking team",
]


def long_table() -> str:
    """13 weeks x 3 regions x 4 crews = 156 rows; deterministic."""
    import datetime as dt
    rnd = random.Random(20260331)
    out = [
        "| HDR-ALPHA Row | Region | Crew | Week starting | Fitted | Failed visits | Crew notes |",
        "|:----------|:-------|:----|:----------------|------:|------:|:----------------------------------------|",
    ]
    i = 0
    for week in range(13):
        monday = dt.date(2026, 1, 5) + dt.timedelta(days=7 * week)
        for region in REGIONS:
            for crew in "ABCD":
                i += 1
                fitted = rnd.randint(350, 600)
                failed = rnd.randint(5, 40)
                note = NOTES[rnd.randrange(len(NOTES))]
                tag = f"R{i:03d}"
                out.append(f"| {tag} | {region} | {region[0]}{crew} | {monday.day} {monday:%B} 2026 | {fitted} | {failed} | {tag}-TOP {note}. {tag}-BOT |")
    return "\n".join(out)


EXC_REASONS = [
    ("Meter exchange in the period", "Waited for the closing read of the old meter, then billed"),
    ("Read outside the expected range", "Read confirmed by a photo from the customer, billed on the read"),
    ("Tariff change on the statement date", "Billed on the new tariff from the change date"),
    ("Account closing in the period", "Moved to the final statement"),
    ("Duplicate supply point on the account", "Second supply point removed by metering, then billed"),
    ("Negative units on the gas line", "Reading corrected by metering, then billed"),
]


def exceptions_table(rows: int = 90) -> str:
    """Exceptions desk register: short cells, about three pages."""
    import datetime as dt
    rnd = random.Random(20260303)
    out = [
        "| Case | Account | Reason held | Held on | Cleared on | Outcome |",
        "|:-----|:--------|:------------------|:--------|:--------|:--------------------------|",
    ]
    for i in range(1, rows + 1):
        reason, outcome = EXC_REASONS[rnd.randrange(len(EXC_REASONS))]
        held = dt.date(2026, 3, 2) + dt.timedelta(days=rnd.randint(0, 2))
        cleared = held + dt.timedelta(days=rnd.choice([1, 1, 1, 2, 2, 3, 4]))
        acct = f"{rnd.randint(10, 99)} {rnd.randint(1000, 9999)} {rnd.randint(1000, 9999)}"
        out.append(f"| EX-{i:03d} | {acct} | {reason} | {held.day} March | {cleared.day} March | {outcome} |")
    return "\n".join(out)


def parse(src: str):
    """Return ordered list of (part_name, text) with markers kept."""
    parts, name, buf = [], None, []
    for line in src.splitlines(keepends=True):
        m = re.match(r"<!-- part:(\w+) -->", line)
        if m:
            if name:
                parts.append((name, "".join(buf)))
            name, buf = m.group(1), []
            continue
        buf.append(line)
    parts.append((name, "".join(buf)))
    return parts


# Document language for every file: `lang` is read by Pandoc, `language` by legivel (docs: Markdown,
# "Language and hyphenation"). Both are plain front matter keys that other tools ignore.
FRONT = "---\nlang: en-GB\nlanguage: en-GB\n---\n\n"


def write(path: Path, text: str) -> None:
    if not text.startswith("---\n"):
        text = FRONT + text
    path.write_text(text, encoding="utf-8")


def strip_blocks(text: str, drop_features: bool, drop_toc: bool) -> str:
    if drop_features:
        text = re.sub(r"<!-- feature:\w+ -->.*?<!-- /feature -->\n?", "", text, flags=re.S)
    if drop_toc:
        text = re.sub(r"<!-- toc -->.*?<!-- /toc -->\n?", "", text, flags=re.S)
    text = re.sub(r"^<!-- /?(feature(:\w+)?|toc) -->\n", "", text, flags=re.M)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def features_of(text: str, feature: str) -> list[str]:
    return re.findall(rf"<!-- feature:{feature} -->\n(.*?)<!-- /feature -->", text, flags=re.S)


def main():
    src = SRC.read_text(encoding="utf-8").replace("@@LONGTABLE@@", long_table()).replace("@@EXCEPTIONS@@", exceptions_table())
    parts = parse(src)
    by_name = dict(parts)
    full_raw = "".join(t for _, t in parts)

    write(ROOT / "full.md", strip_blocks(full_raw, False, False))
    # common.md is CommonMark + GFM tables + code only: GitHub alert markers become plain blockquotes.
    common = re.sub(r"^> \[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\n", "", strip_blocks(full_raw, True, True), flags=re.M)
    write(ROOT / "common.md", common)
    for fname, names in PART_FILES.items():
        body = "".join(by_name[n] for n in names)
        if names[0] != "front":
            body = f"# Ardleigh Grid operations handbook, March 2026 ({fname[5:-3].replace('part', 'part ')})\n\n" + body
        write(ROOT / fname, strip_blocks(body, False, False))

    feat = ROOT / "features"
    feat.mkdir(exist_ok=True)
    # Mermaid: every diagram with the heading line that precedes it.
    mer = ["# Ardleigh Grid diagrams\n\nEvery diagram of the handbook, in order. Reference ZQ20-MERMAID.\n"]
    for name, text in parts:
        for m in re.finditer(r"(#{2,3} [^\n]+)\n+(?:[^\n]*\n)*?<!-- feature:mermaid -->\n(.*?)<!-- /feature -->", text, flags=re.S):
            mer.append(f"## {m.group(1).lstrip('#').strip()}\n\n{m.group(2)}")
    # The overview diagram has no heading before it in the front part.
    front_mer = features_of(by_name["front"], "mermaid")[0]
    mer.insert(1, f"## Overview\n\n{front_mer}")
    write(feat / "mermaid.md", strip_blocks("\n".join(dict.fromkeys(mer)), False, False))

    math = ["# Ardleigh Grid formulas\n\nReference ZQ21-MATH.\n"]
    math += features_of(by_name["front"], "math") + features_of(by_name["statement"], "math")
    math.append(by_name["math"])
    write(feat / "math.md", strip_blocks("\n".join(math), False, False))

    for f in ["arabic", "cjk", "devanagari"]:
        body = "\n".join(features_of(by_name[f], f))
        body = re.sub(r"^## ", "# ", body, count=1, flags=re.M)
        write(feat / f"{f}.md", strip_blocks(body, False, False))

    lt = re.sub(r"^## ", "# ", by_name["longtable"], count=1, flags=re.M)
    write(feat / "longtable.md", strip_blocks(lt, False, False))

    toc = "# Ardleigh Grid procedures\n\nReference ZQ22-TOC.\n\n[TOC]\n\n" + by_name["switch"] + by_name["debit"]
    write(feat / "toc.md", strip_blocks(toc, True, False))

    for name in ["header-footer.md", "callouts.md"]:
        write(feat / name, (ROOT / "src" / name).read_text(encoding="utf-8"))

    for p in sorted(ROOT.glob("*.md")) + sorted(feat.glob("*.md")):
        print(f"{p.relative_to(ROOT)}: {len(p.read_bytes())} bytes, {p.read_text().count(chr(10))} lines")


if __name__ == "__main__":
    main()
