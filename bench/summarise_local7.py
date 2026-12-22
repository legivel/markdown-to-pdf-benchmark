#!/usr/bin/env python3
"""Summarise the run 7: hyperfine JSON + checks.jsonl (+ visual.csv, verapdf-ua.csv) -> checks.csv and Markdown.
Run 7 (the audit of run 6):
- Correctness gates and capability gates (toc, callouts, header_footer) in separate columns, as lists. No «X/Y passed»
  totals: the number of gates differs per document and per config, so totals compared unlike things.
- Text layer: per row, how many of the four extractors read the script at >= 98 % word recall, next to the letter
  error per extractor.
- md-to-pdf best-effort: a note under every table that has it: its marked extensions are written by the harness
  (configs/md-to-pdf-best.cjs), not published plugins.
- The run 3's mermaid.md pair section is removed (its batches were dropped in run 6).
- Cold: `cold-start-legivel-*` (server start + first request, comparable with the CLI rows) next to `cold-legivel-*`
  (first request on a just-started server); read from hyperfine/ and, for run 6, hyperfine-post/.
- Accessible variant: one row per (accessibility config, document): written or refused (untimed record in
  a11y-untimed/), veraPDF UA-1, UA-2 and the claimed standard, tagging details, correctness gates failed.
- Re-runs: batches with a failed attempt in hyperfine-failed/ are listed with both attempts (run 7 re-run rule).

Run 6 (copy of summarise_local4.py, changed before the timed run):
- legivel `untagged` replaces `tagged` (legivel tags every PDF by default); `archive` is the untimed PDF/A-4 file.
- header_footer is configured for every best-effort config (each tool's documented route, convert.sh, chrome-lib.mjs).
- syntax_leak (new gate, checks.py) is judged for every config, like bookmarks and tagged.
- veraPDF: the claimed standard of each file (XMP) and its result are reported next to UA-1 and UA-2.
- Text layer: a fourth extractor, PDFium. Cold: legivel cold (server started before each run) next to the CLI tools.

Usage: summarise_local7.py <results-dir>   (prints Markdown; writes <results-dir>/checks.csv)
Written while the timing ran (analysis only: it reads results, it never runs a tool).

Gate states: pass, fail, n/c (not configured). One rule for every tool, legivel included (the audit of run 3 finding 1).
- toc, callouts, header_footer: n/c unless the config reads the corpus syntax (CONFIGURED), as in runs 2 and 3.
- md-to-pdf best-effort: mermaid and math are configured (`script`, finding 5) and judged like every other config.
- arabic_page: n/c on the plain corpus for every tool (no direction markup given); a gate on the RTL variant.
- bookmarks, tagged: judged for every config (defaults as they come). veraPDF UA-1 / UA-2: reported, not gated.
- math: no TeX leak, a math font or vector paths, and a laid-out fraction on the math pages (finding 9).
"""
import csv
import json
import statistics
import sys
from pathlib import Path

CAPABILITY = {"toc", "callouts", "header_footer"}
LEG = {"toc", "callouts", "header_footer"}
CONFIGURED = {
    ("legivel", c): LEG for c in ("default", "untagged", "tagged", "archive", "default-nonce-in-blocks", "cache-fixed-label",
                                  "cache-fresh-nonce")
}
CONFIGURED.update({
    ("pandoc-typst", "best-effort"): {"toc", "callouts", "header_footer"},
    ("pandoc-typst", "best-effort-static-fonts"): {"toc", "callouts", "header_footer"},
    ("pandoc-typst", "best-effort-ua1"): {"toc", "callouts", "header_footer"},
    ("pandoc-weasyprint", "best-effort"): {"toc", "callouts", "header_footer"},
    ("pandoc-weasyprint", "best-effort-static-fonts"): {"toc", "callouts", "header_footer"},
    ("md-to-pdf", "best-effort"): {"callouts", "header_footer"},
    ("md-to-pdf", "best-effort-static-fonts"): {"callouts", "header_footer"},
    ("chrome-print", "best-effort"): {"callouts", "header_footer"},
    ("chrome-print", "best-effort-static-fonts"): {"callouts", "header_footer"},
    ("chrome-print", "best-effort-warm-browser"): {"callouts", "header_footer"},
    ("chrome-print", "best-effort-warm-page"): {"callouts", "header_footer"},
})
CONFIGS = ["default", "best-effort", "best-effort-ua1", "default-warm-browser", "best-effort-warm-browser", "best-effort-warm-page",
           "best-effort-static-fonts", "untagged", "tagged", "archive", "default-nonce-in-blocks", "cache-fixed-label",
           "cache-fresh-nonce"]
TOOLS = ("pandoc-typst", "pandoc-weasyprint", "md-to-pdf", "chrome-print", "legivel")
ORDER = {"full": 0, "rtl-full": 1, "full-part1": 2, "full-part2": 3, "full-part3": 4, "rtl-full-part3": 5, "common": 6,
         "common-nofootnotes": 6}
MAIN = {"default", "best-effort", "default-warm-browser", "best-effort-warm-browser", "best-effort-warm-page", "untagged"}


def stats(xs):
    xs = sorted(xs)
    q = statistics.quantiles(xs, n=4, method="inclusive") if len(xs) > 1 else [xs[0]] * 3
    return q[1], q[2] - q[0], xs[0], xs[-1]


def split_name(stem):
    for cfg in sorted(CONFIGS, key=len, reverse=True):
        for tool in TOOLS:
            pre = f"{tool}-{cfg}-"
            if stem.startswith(pre):
                return tool, cfg, stem[len(pre):]
    return None


def doc_key(c):
    return split_name(f"{c['tool']}-{Path(c['pdf']).stem}")


def load_csv(p, key):
    if not p.exists():
        return {}
    return {key(r): r for r in csv.DictReader(open(p))}


def gate_states(c, doc, visual):
    tool, cfg = c["tool"], c["config"]
    conf = CONFIGURED.get((tool, cfg), set())
    st = {}
    for k, v in c.get("gates", {}).items():
        if k == "arabic_direction":
            if c.get("variant") != "rtl":
                st["arabic_page"] = "n/c"
                continue
            vis = visual.get((tool, cfg, doc, "arabic_page"))
            st["arabic_page"] = "pass" if v and (vis is None or vis["ok"] == "yes") else "fail"
            continue
        if k == "devanagari_page":
            vis = visual.get((tool, cfg, doc, "devanagari_page"))
            st[k] = "pass" if v and (vis is None or vis["ok"] == "yes") else "fail"
            continue
        st[k] = ("pass" if v else "fail") if (k not in CAPABILITY or k in conf) else "n/c"
    for k in c.get("failed", []):
        if k == "output_missing":
            st[k] = "fail"
    return st


HARNESS_NOTE = ("md-to-pdf best-effort: footnotes, callouts and maths come from marked extensions written by this "
                "harness (configs/md-to-pdf-best.cjs), not from published plugins; Mermaid runs through md-to-pdf's "
                "documented `script` option. The published footnote and alert plugins "
                "need marked 7 or later; md-to-pdf 5.2.5 ships marked 4.3.0. The published KaTeX plugin accepts marked 4 "
                "but needs KaTeX below 0.19.")
EXTRACTORS = ("pdftotext", "pymupdf", "pdfkit", "pdfium")


def split_gates(s):
    """(correctness failed, capability passed, capability failed, not configured), each a sorted list."""
    fail = sorted(g for g, v in s.items() if v == "fail")
    return ([g for g in fail if g not in CAPABILITY], sorted(g for g, v in s.items() if v == "pass" and g in CAPABILITY),
            [g for g in fail if g in CAPABILITY], sorted(g for g, v in s.items() if v == "n/c"))


def pymupdf_title(pdf):
    try:
        import pymupdf
        return pymupdf.open(pdf).metadata.get("title", "")
    except Exception:
        return ""


def cell(xs):
    return ", ".join(xs) or "none"


def direction(c):
    a = c.get("detail", {}).get("arabic")
    if not a:
        return ""
    return "rtl" if a["short_lines_right_aligned"] > a["short_lines_left_aligned"] else "ltr"


def main(res: Path):
    visual = load_csv(res / "visual.csv", lambda r: (r["tool"], r["config"], r["doc"], r["check"]))
    vera = load_csv(res / "verapdf-ua.csv", lambda r: (r["tool"], r["config"], r["doc"], r["flavour"]))
    checks = [json.loads(ln) for ln in (res / "checks" / "checks.jsonl").read_text().splitlines() if ln.strip()]
    by, states = {}, {}
    for c in checks:
        key = doc_key(c)
        by[key] = c
        states[key] = gate_states(c, key[2], visual)
    with open(res / "checks.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["tool", "config", "doc", "variant", "pages", "page_size", "bytes", "fonts", "passed", "failed",
                    "not_configured", "direction_measured", "detail"])
        for k, c in sorted(by.items()):
            s = states[k]
            w.writerow([*k, c.get("variant", ""), c.get("pages", ""), c.get("page_size", ""), c.get("bytes", ""),
                        " ".join(c.get("fonts", [])), " ".join(g for g, v in s.items() if v == "pass"),
                        " ".join(g for g, v in s.items() if v == "fail"), " ".join(g for g, v in s.items() if v == "n/c"),
                        direction(c), json.dumps(c.get("detail", {}), ensure_ascii=False)])

    rows = {}
    for hf in sorted((res / "hyperfine").glob("*.json")):
        if hf.name.startswith("cold-"):
            continue
        tool, cfg, doc = split_name(hf.stem)
        if not hf.read_text().strip():  # run 6: hyperfine stopped on a failed run (no -i): no times
            rows[(tool, cfg, doc)] = (None, "stopped at the failing run", None)
            continue
        ms = json.loads(hf.read_text())["results"][0]["measurements"]
        times = [m["time_wall_clock"]["value"] for m in ms]
        fails = sum(1 for m in ms if m.get("exit_code", 0) != 0)
        if fails:  # run 7 (-i): a batch whose final attempt has a failed run failed twice; no times reported
            rows[(tool, cfg, doc)] = (None, f"{fails}/{len(ms)} runs failed", None)
            continue
        rss = statistics.median(m["memory_peak_resident"]["value"] for m in ms) / 1e6
        rows[(tool, cfg, doc)] = (times, fails, rss)

    failed_attempts = {}
    for hf in sorted((res / "hyperfine-failed").glob("*.json")) if (res / "hyperfine-failed").exists() else []:
        # run 7: <name>-attempt<N>.json (run_local.py); run 6, moved by hand: failed-attempt<N>-<name>.json
        name = hf.stem.split("-", 2)[2] if hf.stem.startswith("failed-attempt") else hf.stem.rsplit("-attempt", 1)[0]
        failed_attempts.setdefault(name, []).append(hf)

    def line(tool, cfg, doc, compact=False):
        times, fails, rss = rows[(tool, cfg, doc)]
        cf, cp, capf, nc = split_gates(states.get((tool, cfg, doc), {}))
        if times is None:  # failed twice (run 7 rule) or stopped (run 6); the .txt log holds each run's error output
            c = by.get((tool, cfg, doc))
            pages = c.get("pages", "") if c else "no output"
            return (f"| {tool} | {cfg} | batch failed ({fails}) | {pages} | {cell(cf)} | {cell(cp)} | {cell(capf)} | {', '.join(nc)} |"
                    if compact else
                    f"| {tool} | {cfg} | {doc} | batch failed | – | – | – | {fails} | {pages} | {cell(cf)} | {cell(cp)} | {cell(capf)} | {', '.join(nc)} | – |")
        med, iqr, lo, hi = stats(times)
        c = by.get((tool, cfg, doc))
        pages = c.get("pages", "") if c else "no output"
        if compact:
            return f"| {tool} | {cfg} | {med:.3f} | {pages} | {cell(cf)} | {cell(cp)} | {cell(capf)} | {', '.join(nc)} |"
        rs = "n/a (server)" if tool == "legivel" or "warm" in cfg else f"{rss:.0f}"
        rerun = " (re-run, see below)" if f"{tool}-{cfg}-{doc}" in failed_attempts else ""
        return (f"| {tool} | {cfg} | {doc} | {med:.3f} | {iqr:.3f} | {lo:.3f} | {hi:.3f} | {fails}/{len(times)}{rerun} | {pages} | "
                f"{cell(cf)} | {cell(cp)} | {cell(capf)} | {', '.join(nc)} | {rs} |")

    def note_if_md(keys):
        if any(k[0] == "md-to-pdf" and k[1].startswith("best-effort") for k in keys):
            print(f"\nNote: {HARNESS_NOTE}")

    cfg_order = lambda k: (k[0], CONFIGS.index(k[1]))
    print("Correctness gates apply to every config. Capability gates (toc, callouts, header_footer) are judged only where "
          "the config has a route for the feature, else «not configured». Lists, not totals: the gates differ per "
          "document.")
    for doc in ("full", "rtl-full"):
        print(f"\n### Compact: {doc}\n")
        print("| Tool | Config | Median s | Pages | Correctness gates failed | Capability passed | Capability failed | Not configured |")
        print("|---|---|---:|---:|---|---|---|---|")
        keys = sorted((k for k in rows if k[2] == doc and k[1] in MAIN), key=cfg_order)
        for k in keys:
            print(line(*k, compact=True))
        note_if_md(keys)

    print("\n### Bookmarks and tagging (full.md, plain corpus)\n")
    print("| Tool | Config | Outline entries (source 84) | Levels match | Targets right | bookmarks | Tagged (pdfinfo) | StructTreeRoot | /Lang | H1-H6 tags match | TH / tables | Figures with Alt / Figures (Mermaid in source) | Formula | tagged | veraPDF UA-1 | veraPDF UA-2 | Claims (XMP) | veraPDF, claimed standard |")
    print("|---|---|---:|---|---:|---|---|---|---|---|---|---|---:|---|---|---|---|---|")
    for k in sorted((k for k in by if k[2] == "full" and k[1] in MAIN), key=cfg_order):
        d = by[k]["detail"]
        b, t = d.get("bookmarks", {}), d.get("tagged", {})
        s = states[k]

        def v(fl):
            r = vera.get((k[0], k[1], "full", fl))
            return "not run" if not r else (f"pass" if r["compliant"] == "true" else f"fail ({r['failed_rules']} rules)")
        cl = (vera.get((k[0], k[1], "full", "ua1")) or {}).get("claims", "")
        claimed = "; ".join(f"{x}: {v(x)}" for x in cl.split()) or "claims none"
        print(f"| {k[0]} | {k[1]} | {b.get('outline_entries')} | {'yes' if b.get('levels_match') else 'no'} | "
              f"{b.get('targets_on_right_page')} | {s.get('bookmarks')} | {'yes' if t.get('tagged_pdfinfo') else 'no'} | "
              f"{'yes' if t.get('struct_tree_root') else 'no'} | {t.get('lang') or 'none'} | "
              f"{'yes' if t.get('heading_levels_match') else 'no'} ({t.get('headings_tagged')}/{t.get('headings_source')}"
              f"{', TOC title dropped' if t.get('toc_title_headings_dropped') else ''}) | {t.get('TH')} / {t.get('Table')} tagged, "
              f"{t.get('tables_source')} in source | {t.get('figures_with_alt')} / {t.get('Figure')} ({t.get('mermaid_source')}) | "
              f"{t.get('Formula')} | {s.get('tagged')} | {v('ua1')} | {v('ua2')} | {cl or 'none'} | {claimed} |")

    a11y = sorted({k for k in by if k[2].startswith("a11y-")} | {
        split_name(h.stem) for h in (res / "a11y-untimed" / "hyperfine").glob("*.json") if split_name(h.stem)}
        if (res / "a11y-untimed" / "hyperfine").exists() else {k for k in by if k[2].startswith("a11y-")},
        key=lambda k: (k[0], ORDER.get(k[2][5:], 9), k[2]))
    if a11y:
        print("\n### Accessible variant: each tool's accessibility option, every document\n")
        print("| Tool | Config | Doc | PDF written | veraPDF UA-1 | veraPDF UA-2 | Claims (XMP) | Claimed standard | Title | H tags match | Figures with Alt / Figures | Formula | Correctness gates failed |")
        print("|---|---|---|---|---|---|---|---|---|---|---|---:|---|")
        for k in a11y:
            c = by.get(k)
            hf = res / "a11y-untimed" / "hyperfine" / f"{k[0]}-{k[1]}-{k[2]}.json"
            if c is None:
                err = (res / "a11y-untimed" / "hyperfine" / f"{k[0]}-{k[1]}-{k[2]}.txt")
                first = next((ln for ln in err.read_text(errors="replace").splitlines() if "error" in ln.lower()), "") if err.exists() else ""
                print(f"| {k[0]} | {k[1]} | {k[2]} | no: {first[:90].replace('|', '/')} | – | – | – | – | – | – | – | – | – |")
                continue
            t = c["detail"].get("tagged", {})

            def va(fl):
                r = vera.get((k[0], k[1], k[2], fl))
                return "not run" if not r else ("pass" if r["compliant"] == "true" else f"fail ({r['failed_rules']} rules)")
            cl = (vera.get((k[0], k[1], k[2], "ua1")) or {}).get("claims", "")
            claimed = "; ".join(f"{x}: {va(x)}" for x in cl.split()) or "claims none"
            cf = split_gates(states.get(k, {}))[0]
            title = (pymupdf_title(c["pdf"]) or "none")[:40]
            print(f"| {k[0]} | {k[1]} | {k[2]} | yes | {va('ua1')} | {va('ua2')} | {cl or 'none'} | {claimed} | {title} | "
                  f"{'yes' if t.get('heading_levels_match') else 'no'} | {t.get('figures_with_alt')} / {t.get('Figure')} | "
                  f"{t.get('Formula')} | {cell(cf)} |")

    print("\n### Maths layout probe (fractions laid out on the math pages)\n")
    print("| Tool | Config | feature-math: fractions laid out (source \\frac: 6) | math gate | full: fractions on math pages | math gate |")
    print("|---|---|---:|---|---:|---|")
    for tc in sorted({(k[0], k[1]) for k in by if k[1] in MAIN}, key=lambda k: (k[0], CONFIGS.index(k[1]))):
        a, b = by.get((*tc, "feature-math"), {}), by.get((*tc, "full"), {})
        fa = a.get("detail", {}).get("math", {}).get("fractions_laid_out")
        fb = b.get("detail", {}).get("math", {}).get("fractions_laid_out")
        print(f"| {tc[0]} | {tc[1]} | {fa} | {states.get((*tc, 'feature-math'), {}).get('math')} | {fb} | {states.get((*tc, 'full'), {}).get('math')} |")

    print("\n### Per feature file (gate of the file)\n")
    tcs = sorted({(k[0], k[1]) for k in by if k[1] in MAIN}, key=lambda k: (k[0], CONFIGS.index(k[1])))
    print("| Feature file (gate) | " + " | ".join(f"{t} {c}" for t, c in tcs) + " |")
    print("|---|" + "---|" * len(tcs))
    for doc, gate in (("feature-arabic", "arabic_text"), ("rtl-feature-arabic", "arabic_page"), ("feature-callouts", "callouts"),
                      ("feature-cjk", "cjk"), ("feature-devanagari", "devanagari_text"), ("feature-devanagari", "devanagari_page"),
                      ("feature-header-footer", "header_footer"), ("feature-longtable", "longtable"), ("feature-math", "math"),
                      ("feature-mermaid", "mermaid"), ("feature-toc", "toc"), ("full", "bookmarks"), ("full", "tagged"),
                      ("full", "syntax_leak"), ("feature-callouts", "syntax_leak")):
        cells = []
        for tc in tcs:
            s = states.get((*tc, doc))
            cells.append("–" if s is None else {"pass": "pass", "fail": "FAIL", "n/c": "n/c"}.get(s.get(gate), "–"))
        print(f"| {doc}.md ({gate}) | " + " | ".join(cells) + " |")
    note_if_md(tcs)

    print("\n### Text layer per script: variable vs static Noto (feature files)\n")
    print("| Script | Tool | Config | Recall pdftotext | Recall PyMuPDF | Recall PDFKit | Recall PDFium | Extractors at >= 98 % (of 4) | Letter error pdftotext / PyMuPDF / PDFKit / PDFium | Letter error, lines reversed (pdftotext) | Type 3 faces | Text layer | Page (RTL variant for Arabic) | Direction without markup |")
    print("|---|---|---|---:|---:|---:|---:|---:|---|---:|---:|---|---|---|")
    for script, doc in (("Arabic", "feature-arabic"), ("Devanagari", "feature-devanagari")):
        for k in sorted((k for k in by if k[2] == doc), key=cfg_order):
            if k[1] in ("cache-fixed-label", "cache-fresh-nonce", "default-nonce-in-blocks"):
                continue
            c = by[k]
            d = c["detail"]["arabic" if script == "Arabic" else "devanagari"]
            tl = d["text_layer"]["per_extractor"]
            r = [tl.get(x, {}).get("word_recall") for x in EXTRACTORS]
            ok98 = sum(1 for x in r if x is not None and x >= 0.98)
            le = " / ".join(f"{tl.get(x, {}).get('letter_error', float('nan')):.2f}" for x in ("pdftotext", "pymupdf", "pdfkit", "pdfium"))
            rev = tl["pdftotext"]["letter_error_lines_reversed"]
            t3 = c["detail"].get("fonts", {}).get("type3_faces")
            s = states[k]
            if script == "Arabic":
                page = states.get((k[0], k[1], "rtl-feature-arabic"), {}).get("arabic_page", "not run on the variant")
                dwm, text = ("yes" if direction(c) == "rtl" else "no"), s.get("arabic_text")
            else:
                page, dwm, text = s.get("devanagari_page"), "", s.get("devanagari_text")
            print(f"| {script} | {k[0]} | {k[1]} | {r[0]:.0%} | {r[1]:.0%} | {r[2]:.0%} | {r[3]:.0%} | {ok98} | {le} | {rev:.2f} | {t3} | {text} | {page} | {dwm} |")

    print("\n### Cache test (legivel): fixed visible label vs fresh visible nonce\n")
    print("| Doc | cache-fixed-label median s (IQR) | cache-fresh-nonce median s (IQR) | Difference |")
    print("|---|---:|---:|---:|")
    for doc in sorted({k[2] for k in rows if k[1] == "cache-fresh-nonce"}, key=lambda d: (ORDER.get(d, 9), d)):
        a, b = rows[("legivel", "cache-fixed-label", doc)][0], rows[("legivel", "cache-fresh-nonce", doc)][0]
        ma, ia, _, _ = stats(a)
        mb, ib, _, _ = stats(b)
        print(f"| {doc} | {ma:.4f} ({ia:.4f}) | {mb:.4f} ({ib:.4f}) | {mb - ma:+.4f} ({(mb - ma) / ma:+.1%}) |")

    print("\n### Cold (full.md, N = 10; CLI tools: process start included, tool caches emptied before each run)\n")
    print("| Tool | Config | What is timed | Median s | IQR | Min | Max | Runs failed |")
    print("|---|---|---|---:|---:|---:|---:|---:|")
    colds = sorted((res / "hyperfine").glob("cold-*.json"))
    if (res / "hyperfine-post").exists():
        colds += sorted((res / "hyperfine-post").glob("cold-start-*.json"))
    for hf in sorted(colds, key=lambda h: h.stem.removeprefix("cold-start-").removeprefix("cold-")):
        start = hf.stem.startswith("cold-start-")
        tool, cfg, _ = split_name(hf.stem.removeprefix("cold-start-").removeprefix("cold-"))
        what = ("server start + /health + first request" if start else "first request on a just-started server"
                if tool == "legivel" else "process start + conversion")
        if not hf.read_text().strip():
            print(f"| {tool} | {cfg} | {what} | failed | – | – | – | batch failed |")
            continue
        ms = json.loads(hf.read_text())["results"][0]["measurements"]
        med, iqr, lo, hi = stats([m["time_wall_clock"]["value"] for m in ms])
        print(f"| {tool} | {cfg} | {what} | {med:.3f} | {iqr:.3f} | {lo:.3f} | {hi:.3f} | {sum(1 for m in ms if m.get('exit_code', 0))}/{len(ms)} |")
    print("\nOnly the «server start» and «process start» rows compare like with like. The legivel first-request row "
          "leaves out the server start.")

    print("\n### Fonts per config (all outputs of the config)\n")
    print("| Tool | Config | Non-Noto faces (outputs) | Type 3 faces (max per file) | Mermaid drawn as |")
    print("|---|---|---|---:|---|")
    for tc in sorted({(k[0], k[1]) for k in by}, key=lambda k: (k[0], CONFIGS.index(k[1]))):
        cs = [c for k, c in by.items() if (k[0], k[1]) == tc]
        non = {}
        for c in cs:
            for f in c["detail"].get("fonts", {}).get("non_noto", []):
                non.setdefault(f, set()).add(doc_key(c)[2])
        t3 = max(c["detail"].get("fonts", {}).get("type3_faces", 0) for c in cs)
        mer = sorted({("source printed" if c["detail"]["mermaid"]["leak"] else c["detail"]["mermaid"]["drawn_as"])
                      for c in cs if "mermaid" in c["detail"]})
        print(f"| {tc[0]} | {tc[1]} | {'; '.join(f'{f} ({len(d)})' for f, d in sorted(non.items())) or 'none'} | {t3} | {', '.join(mer)} |")

    # Run 7 (the audit of run 6): what each row times, and CPU beside wall clock. A CLI row starts a new process
    # per run (hyperfine's user + system include the tool's child processes); a service row talks to a process that is
    # already running (legivel's local server; Chrome's warm browser or page service). legivel's server CPU comes from
    # ps around each batch (legivel-server-cpu.csv, warm-ups included); the Chrome services' own CPU is not measured.
    cpu_srv = {}
    if (res / "legivel-server-cpu.csv").exists():
        for r in csv.DictReader(open(res / "legivel-server-cpu.csv")):
            cpu_srv[r["batch"]] = float(r["cpu_ms_per_request"])
    print("\n### Speed with run type and CPU per run (common and full)\n")
    print("| Tool | Config | Doc | Run type | Median wall s | Median client CPU s (user + system) | Server CPU ms per request |")
    print("|---|---|---|---|---:|---:|---:|")
    for k in sorted((k for k in rows if k[2] in ("common", "common-nofootnotes", "full")), key=lambda k: (k[2], k[0], CONFIGS.index(k[1]))):
        times = rows[k][0]
        if times is None:
            continue
        hf = res / "hyperfine" / f"{k[0]}-{k[1]}-{k[2]}.json"
        ms = json.loads(hf.read_text())["results"][0]["measurements"]
        cpu = statistics.median(m["time_user"]["value"] + m["time_system"]["value"] for m in ms) if ms and "time_user" in ms[0] else None
        service = k[0] == "legivel" or "warm" in k[1]
        kind = "running service" if service else "new process"
        srv = cpu_srv.get(f"{k[0]}-{k[1]}-{k[2]}")
        srv_s = f"{srv:.1f}" if srv is not None else ("not measured" if service else "–")
        print(f"| {k[0]} | {k[1]} | {k[2]} | {kind} | {stats(times)[0]:.3f} | {'' if cpu is None else f'{cpu:.3f}'} | {srv_s} |")

    # Run 7: file size per document, with the gates each file passes beside it.
    size_csv = res / "size-breakdown.csv"
    if size_csv.exists():
        print("\n### File size (kB) and what it holds\n")
        print("Shares come from a copy with object streams off (tools/size_breakdown.py). «gen» = the same file with "
              "object streams generated and every stream recompressed at zlib 9, a bound without changing content.\n")
        print("| Tool | Config | Doc | kB | gen kB | Fonts | Content | Structure tree | Images | Correctness gates failed |")
        print("|---|---|---|---:|---:|---:|---:|---:|---:|---|")
        for r in sorted(csv.DictReader(open(size_csv)), key=lambda r: r["pdf"]):
            tool = Path(r["pdf"]).parent.name
            cfg, doc = split_name(f"{tool}-{Path(r['pdf']).stem}")[1:]
            n = int(r["normalised_bytes"]) or 1
            pct = lambda x: f"{100 * int(r[x + '_bytes']) / n:.0f} %"
            cf = split_gates(states.get((tool, cfg, doc), {}))[0]
            print(f"| {tool} | {cfg} | {doc} | {int(r['size_bytes']) / 1024:.0f} | {int(r['size_objstm_bytes'] or 0) / 1024:.0f} | "
                  f"{pct('fonts')} | {pct('content')} | {pct('struct')} | {pct('images')} | {cell(cf)} |")

    print("\n### All batches (warm, N = 20 after 3 warm-ups)\n")
    print("| Tool | Config | Doc | Median s | IQR | Min | Max | Runs failed | Pages | Correctness gates failed | Capability passed | Capability failed | Not configured | Peak RSS MB (median) |")
    print("|---|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|")
    for k in sorted(rows, key=lambda k: (ORDER.get(k[2], 9), k[2], k[0], CONFIGS.index(k[1]))):
        print(line(*k))
    note_if_md(rows)

    print("\n### Re-runs (run 7 rule: a failed batch runs once more in full; both attempts kept)\n")
    if not failed_attempts:
        print("None.")
    else:
        print("| Batch | Failed attempt: runs failed / runs | Re-run: runs failed / runs | Error output |")
        print("|---|---:|---:|---|")
        def rate(p):
            txt = p.read_text().strip() if p.exists() else ""
            if not txt:
                return "stopped at the failing run (run 6, no -i)"
            ms = json.loads(txt)["results"][0]["measurements"]
            return f"{sum(1 for m in ms if m.get('exit_code', 0))}/{len(ms)}"
        for name, files in sorted(failed_attempts.items()):
            for hf in files:  # the re-run's own file: hyperfine/<name>.json (warm and cold batches alike)
                print(f"| {name} | {rate(hf)} | {rate(res / 'hyperfine' / f'{name}.json')} | hyperfine-failed/{hf.stem}.txt |")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
