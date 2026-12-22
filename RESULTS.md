# Full results

Every table of the run of 23 Nov 2026, as the run's own scripts wrote them (`bench/summarise_local7.py`, `bench/summarise_load.py`). The same tables are in `results/local13-2026-11-23/summary-tables.md` and `results/local13-2026-11-23/load-tables.md`. Names are explained in [METHOD.md](METHOD.md).

## Reading notes

Some table notes below say that md-to-pdf's formulas come from an extension written by us. That note is out of date: md-to-pdf's formulas use the published marked-katex-extension 5.1.13 with its own KaTeX 0.18.10 (`bench/configs/md-to-pdf-best.cjs`). Its footnote and callout extensions are written by us.

Three kinds of cell are rounded twice in these tables, because the stored value was already rounded. The report gives the value rounded once from the raw count:

- Text layer per script, Devanagari, Pandoc + Typst (three setups), PyMuPDF: the table prints 100%. PyMuPDF recovers 198 of 199 words, which is 99 %.
- Text layer per script, Arabic, Chrome print and md-to-pdf with static fonts, PyMuPDF: the table prints 12%. PyMuPDF recovers 22 of 192 words, which is 11 %.
- Every tool, md-to-pdf with its own options, 1 at once: the table prints 36. The run made 36 documents in 60.8989 s, which is 35.47 a minute before rounding, and 35 rounded once.

Memory is in MB of 1,000,000 bytes. File sizes are in kB of 1,024 bytes. "This Mac" is the test computer.

## Checks, standards, text, sizes and speed

Correctness gates apply to every config. Capability gates (toc, callouts, header_footer) are judged only where the config has a route for the feature, else «not configured». Lists, not totals: the gates differ per document.

### Compact: full

| Tool | Config | Median s | Pages | Correctness gates failed | Capability passed | Capability failed | Not configured |
|---|---|---:|---:|---|---|---|---|
| chrome-print | default | 0.661 | 47 | arabic_text, bookmarks, devanagari_text, longtable, math, mermaid, syntax_leak | none | none | arabic_page, callouts, toc |
| chrome-print | best-effort | 1.297 | 51 | arabic_text, devanagari_text | callouts | none | arabic_page, toc |
| chrome-print | default-warm-browser | 0.231 | 47 | arabic_text, bookmarks, devanagari_text, longtable, math, mermaid, syntax_leak | none | none | arabic_page, callouts, toc |
| chrome-print | best-effort-warm-browser | 0.846 | 51 | arabic_text, devanagari_text | callouts | none | arabic_page, toc |
| chrome-print | best-effort-warm-page | 0.469 | 51 | arabic_text, devanagari_text | callouts | none | arabic_page, toc |
| legivel | default | 0.089 | 45 | none | callouts, toc | none | arabic_page |
| legivel | untagged | 0.083 | 45 | tagged | callouts, toc | none | arabic_page |
| md-to-pdf | default | 1.730 | 45 | arabic_text, bookmarks, devanagari_text, longtable, math, mermaid, syntax_leak | none | none | arabic_page, callouts, toc |
| md-to-pdf | best-effort | 2.880 | 49 | arabic_text, devanagari_text | callouts | none | arabic_page, toc |
| pandoc-typst | default | 0.520 | 27 | arabic_text, devanagari_text, longtable, mermaid, sentinels | none | none | arabic_page, callouts, toc |
| pandoc-typst | best-effort | 3.898 | 49 | arabic_text, devanagari_text | callouts, toc | none | arabic_page |
| pandoc-weasyprint | default | 2.260 | 47 | arabic_text, devanagari_text, fonts_noto, longtable, math, mermaid, tagged | none | none | arabic_page, callouts, toc |
| pandoc-weasyprint | best-effort | 7.069 | 53 | arabic_text, devanagari_text, fonts_noto | callouts, toc | none | arabic_page |

Note: md-to-pdf best-effort: footnotes, callouts and maths come from marked extensions written by this harness (configs/md-to-pdf-best.cjs), not from published plugins; Mermaid runs through md-to-pdf's documented `script` option. The published footnote and alert plugins need marked 7 or later; md-to-pdf 5.2.5 ships marked 4.3.0. The published KaTeX plugin accepts marked 4 but needs KaTeX below 0.19.

### Compact: rtl-full

| Tool | Config | Median s | Pages | Correctness gates failed | Capability passed | Capability failed | Not configured |
|---|---|---:|---:|---|---|---|---|
| chrome-print | best-effort | 1.296 | 51 | arabic_text, devanagari_text | callouts | none | toc |
| chrome-print | best-effort-warm-browser | 0.852 | 51 | arabic_text, devanagari_text | callouts | none | toc |
| chrome-print | best-effort-warm-page | 0.469 | 51 | arabic_text, devanagari_text | callouts | none | toc |
| legivel | default | 0.089 | 45 | none | callouts, toc | none |  |
| legivel | untagged | 0.083 | 45 | tagged | callouts, toc | none |  |
| md-to-pdf | best-effort | 2.879 | 49 | arabic_text, devanagari_text | callouts | none | toc |
| pandoc-typst | best-effort | 3.893 | 49 | arabic_text, devanagari_text | callouts, toc | none |  |
| pandoc-weasyprint | best-effort | 7.052 | 53 | arabic_text, devanagari_text, fonts_noto | callouts, toc | none |  |

Note: md-to-pdf best-effort: footnotes, callouts and maths come from marked extensions written by this harness (configs/md-to-pdf-best.cjs), not from published plugins; Mermaid runs through md-to-pdf's documented `script` option. The published footnote and alert plugins need marked 7 or later; md-to-pdf 5.2.5 ships marked 4.3.0. The published KaTeX plugin accepts marked 4 but needs KaTeX below 0.19.

### Bookmarks and tagging (full.md, plain corpus)

| Tool | Config | Outline entries (source 84) | Levels match | Targets right | bookmarks | Tagged (pdfinfo) | StructTreeRoot | /Lang | H1-H6 tags match | TH / tables | Figures with Alt / Figures (Mermaid in source) | Formula | tagged | veraPDF UA-1 | veraPDF UA-2 | Claims (XMP) | veraPDF, claimed standard |
|---|---|---:|---|---:|---|---|---|---|---|---|---|---:|---|---|---|---|---|
| chrome-print | default | 0 | no | 0 | fail | yes | yes | en-GB | yes (84/84) | 92 / 28 tagged, 28 in source | 0 / 0 (8) | 0 | pass | fail (6 rules) | fail (8 rules) | none | claims none |
| chrome-print | best-effort | 84 | yes | 83 | pass | yes | yes | en-GB | yes (84/84) | 92 / 28 tagged, 28 in source | 0 / 0 (8) | 0 | pass | fail (8 rules) | fail (14 rules) | none | claims none |
| chrome-print | default-warm-browser | 0 | no | 0 | fail | yes | yes | en-GB | yes (84/84) | 92 / 28 tagged, 28 in source | 0 / 0 (8) | 0 | pass | fail (6 rules) | fail (8 rules) | none | claims none |
| chrome-print | best-effort-warm-browser | 84 | yes | 83 | pass | yes | yes | en-GB | yes (84/84) | 92 / 28 tagged, 28 in source | 0 / 0 (8) | 0 | pass | fail (8 rules) | fail (14 rules) | none | claims none |
| chrome-print | best-effort-warm-page | 84 | yes | 83 | pass | yes | yes | en-GB | yes (84/84) | 92 / 28 tagged, 28 in source | 0 / 0 (8) | 0 | pass | fail (8 rules) | fail (14 rules) | none | claims none |
| legivel | default | 84 | yes | 83 | pass | yes | yes | en-GB | yes (84/84) | 92 / 28 tagged, 28 in source | 8 / 8 (8) | 42 | pass | fail (4 rules) | pass | ua2 | ua2: pass |
| legivel | untagged | 84 | yes | 83 | pass | no | no | en-GB | no (0/84) | 0 / 0 tagged, 28 in source | 0 / 0 (8) | 0 | fail | fail (12 rules) | fail (7 rules) | none | claims none |
| md-to-pdf | default | 0 | no | 0 | fail | yes | yes | en-US | yes (84/84) | 92 / 28 tagged, 28 in source | 0 / 0 (8) | 0 | pass | fail (7 rules) | fail (8 rules) | none | claims none |
| md-to-pdf | best-effort | 84 | yes | 83 | pass | yes | yes | en-US | yes (84/84) | 92 / 28 tagged, 28 in source | 0 / 0 (8) | 0 | pass | fail (8 rules) | fail (12 rules) | none | claims none |
| pandoc-typst | default | 84 | yes | 82 | pass | yes | yes | en-GB | yes (84/84) | 92 / 28 tagged, 28 in source | 0 / 0 (8) | 42 | pass | fail (5 rules) | fail (10 rules) | none | claims none |
| pandoc-typst | best-effort | 84 | yes | 83 | pass | yes | yes | en-GB | yes (84/84, TOC title dropped) | 92 / 28 tagged, 28 in source | 8 / 8 (8) | 42 | pass | fail (6 rules) | fail (10 rules) | none | claims none |
| pandoc-weasyprint | default | 84 | yes | 80 | pass | no | no | en-GB | no (0/84) | 0 / 0 tagged, 28 in source | 0 / 0 (8) | 0 | fail | fail (9 rules) | fail (8 rules) | none | claims none |
| pandoc-weasyprint | best-effort | 84 | yes | 82 | pass | yes | yes | en-GB | yes (84/84) | 228 / 50 tagged, 28 in source | 0 / 13 (8) | 0 | pass | fail (5 rules) | fail (6 rules) | ua2 | ua2: fail (6 rules) |

### Accessible variant: each tool's accessibility option, every document

| Tool | Config | Doc | PDF written | veraPDF UA-1 | veraPDF UA-2 | Claims (XMP) | Claimed standard | Title | H tags match | Figures with Alt / Figures | Formula | Correctness gates failed |
|---|---|---|---|---|---|---|---|---|---|---|---:|---|
| chrome-print | best-effort | a11y-full | yes | fail (8 rules) | fail (14 rules) | none | claims none | Ardleigh Grid operations handbook, March | yes | 0 / 0 | 0 | arabic_text, devanagari_text |
| chrome-print | best-effort | a11y-full-part1 | yes | fail (7 rules) | fail (12 rules) | none | claims none | Ardleigh Grid operations handbook, March | yes | 0 / 0 | 0 | none |
| chrome-print | best-effort | a11y-full-part2 | yes | fail (6 rules) | fail (12 rules) | none | claims none | Ardleigh Grid operations handbook, March | yes | 0 / 0 | 0 | none |
| chrome-print | best-effort | a11y-full-part3 | yes | fail (4 rules) | fail (8 rules) | none | claims none | Ardleigh Grid operations handbook, March | yes | 0 / 0 | 0 | arabic_text, devanagari_text |
| chrome-print | best-effort | a11y-common | yes | fail (6 rules) | fail (12 rules) | none | claims none | Ardleigh Grid operations handbook, March | yes | 0 / 0 | 0 | none |
| chrome-print | best-effort | a11y-feature-arabic | yes | fail (2 rules) | fail (6 rules) | none | claims none | 16. Customer notice in Arabic | yes | 0 / 0 | 0 | arabic_text, bookmarks |
| chrome-print | best-effort | a11y-feature-callouts | yes | fail (2 rules) | fail (6 rules) | none | claims none | Callouts | yes | 0 / 0 | 0 | none |
| chrome-print | best-effort | a11y-feature-cjk | yes | fail (1 rules) | fail (4 rules) | none | claims none | 17. Customer notices in Chinese, Japanes | yes | 0 / 0 | 0 | none |
| chrome-print | best-effort | a11y-feature-devanagari | yes | fail (2 rules) | fail (5 rules) | none | claims none | 18. Customer notice in Hindi | yes | 0 / 0 | 0 | devanagari_text |
| chrome-print | best-effort | a11y-feature-header-footer | yes | fail (2 rules) | fail (5 rules) | none | claims none | Running header and page numbers | yes | 0 / 0 | 0 | none |
| chrome-print | best-effort | a11y-feature-longtable | yes | fail (1 rules) | fail (5 rules) | none | claims none | 14. Regional fitting log, January to Mar | yes | 0 / 0 | 0 | none |
| chrome-print | best-effort | a11y-feature-math | yes | fail (2 rules) | fail (5 rules) | none | claims none | Ardleigh Grid formulas | yes | 0 / 0 | 0 | none |
| chrome-print | best-effort | a11y-feature-mermaid | yes | fail (2 rules) | fail (6 rules) | none | claims none | Ardleigh Grid diagrams | yes | 0 / 0 | 0 | none |
| chrome-print | best-effort | a11y-feature-toc | yes | fail (3 rules) | fail (9 rules) | none | claims none | Ardleigh Grid procedures | yes | 0 / 0 | 0 | none |
| legivel | default | a11y-full | yes | fail (4 rules) | pass | ua2 | ua2: pass | Ardleigh Grid operations handbook, March | yes | 8 / 8 | 42 | none |
| legivel | default | a11y-full-part1 | yes | fail (4 rules) | pass | ua2 | ua2: pass | Ardleigh Grid operations handbook, March | yes | 4 / 4 | 7 | none |
| legivel | default | a11y-full-part2 | yes | fail (3 rules) | pass | ua2 | ua2: pass | Ardleigh Grid operations handbook, March | yes | 4 / 4 | 0 | none |
| legivel | default | a11y-full-part3 | yes | fail (2 rules) | pass | ua2 | ua2: pass | Ardleigh Grid operations handbook, March | yes | 0 / 0 | 35 | none |
| legivel | default | a11y-common | yes | fail (3 rules) | pass | ua2 | ua2: pass | Ardleigh Grid operations handbook, March | yes | 0 / 0 | 0 | none |
| legivel | default | a11y-feature-arabic | yes | fail (2 rules) | pass | ua2 | ua2: pass | 16. Customer notice in Arabic | yes | 0 / 0 | 0 | none |
| legivel | default | a11y-feature-callouts | yes | fail (2 rules) | pass | ua2 | ua2: pass | Callouts | yes | 0 / 0 | 0 | none |
| legivel | default | a11y-feature-cjk | yes | fail (2 rules) | pass | ua2 | ua2: pass | 17. Customer notices in Chinese, Japanes | yes | 0 / 0 | 0 | none |
| legivel | default | a11y-feature-devanagari | yes | fail (2 rules) | pass | ua2 | ua2: pass | 18. Customer notice in Hindi | yes | 0 / 0 | 0 | none |
| legivel | default | a11y-feature-header-footer | yes | fail (2 rules) | pass | ua2 | ua2: pass | Running header and page numbers | yes | 0 / 0 | 0 | none |
| legivel | default | a11y-feature-longtable | yes | fail (2 rules) | pass | ua2 | ua2: pass | 14. Regional fitting log, January to Mar | yes | 0 / 0 | 0 | none |
| legivel | default | a11y-feature-math | yes | fail (2 rules) | pass | ua2 | ua2: pass | Ardleigh Grid formulas | yes | 0 / 0 | 42 | none |
| legivel | default | a11y-feature-mermaid | yes | fail (2 rules) | pass | ua2 | ua2: pass | Ardleigh Grid diagrams | yes | 8 / 8 | 0 | none |
| legivel | default | a11y-feature-toc | yes | fail (3 rules) | pass | ua2 | ua2: pass | Ardleigh Grid procedures | yes | 0 / 0 | 0 | none |
| md-to-pdf | best-effort | a11y-full | yes | fail (8 rules) | fail (12 rules) | none | claims none | Ardleigh Grid operations handbook, March | yes | 0 / 0 | 0 | arabic_text, devanagari_text |
| md-to-pdf | best-effort | a11y-full-part1 | yes | fail (7 rules) | fail (10 rules) | none | claims none | Ardleigh Grid operations handbook, March | yes | 0 / 0 | 0 | none |
| md-to-pdf | best-effort | a11y-full-part2 | yes | fail (6 rules) | fail (10 rules) | none | claims none | Ardleigh Grid operations handbook, March | yes | 0 / 0 | 0 | none |
| md-to-pdf | best-effort | a11y-full-part3 | yes | fail (4 rules) | fail (7 rules) | none | claims none | Ardleigh Grid operations handbook, March | yes | 0 / 0 | 0 | arabic_text, devanagari_text |
| md-to-pdf | best-effort | a11y-common | yes | fail (6 rules) | fail (10 rules) | none | claims none | Ardleigh Grid operations handbook, March | yes | 0 / 0 | 0 | none |
| md-to-pdf | best-effort | a11y-feature-arabic | yes | fail (2 rules) | fail (5 rules) | none | claims none | 16. Customer notice in Arabic | yes | 0 / 0 | 0 | arabic_text, bookmarks |
| md-to-pdf | best-effort | a11y-feature-callouts | yes | fail (2 rules) | fail (6 rules) | none | claims none | Callouts | yes | 0 / 0 | 0 | none |
| md-to-pdf | best-effort | a11y-feature-cjk | yes | fail (1 rules) | fail (4 rules) | none | claims none | 17. Customer notices in Chinese, Japanes | yes | 0 / 0 | 0 | none |
| md-to-pdf | best-effort | a11y-feature-devanagari | yes | fail (2 rules) | fail (5 rules) | none | claims none | 18. Customer notice in Hindi | yes | 0 / 0 | 0 | devanagari_text |
| md-to-pdf | best-effort | a11y-feature-header-footer | yes | fail (2 rules) | fail (5 rules) | none | claims none | Running header and page numbers | yes | 0 / 0 | 0 | none |
| md-to-pdf | best-effort | a11y-feature-longtable | yes | fail (1 rules) | fail (4 rules) | none | claims none | 14. Regional fitting log, January to Mar | yes | 0 / 0 | 0 | none |
| md-to-pdf | best-effort | a11y-feature-math | yes | fail (2 rules) | fail (5 rules) | none | claims none | Ardleigh Grid formulas | yes | 0 / 0 | 0 | none |
| md-to-pdf | best-effort | a11y-feature-mermaid | yes | fail (2 rules) | fail (6 rules) | none | claims none | Ardleigh Grid diagrams | yes | 0 / 0 | 0 | none |
| md-to-pdf | best-effort | a11y-feature-toc | yes | fail (3 rules) | fail (8 rules) | none | claims none | Ardleigh Grid procedures | yes | 0 / 0 | 0 | none |
| pandoc-typst | best-effort-ua1 | a11y-full | no: error: PDF/UA-1 error: missing alt text | – | – | – | – | – | – | – | – | – |
| pandoc-typst | best-effort-ua1 | a11y-full-part1 | no: error: PDF/UA-1 error: missing alt text | – | – | – | – | – | – | – | – | – |
| pandoc-typst | best-effort-ua1 | a11y-full-part2 | yes | pass | fail (9 rules) | ua1 | ua1: pass | Ardleigh Grid operations handbook, March | yes | 4 / 4 | 0 | none |
| pandoc-typst | best-effort-ua1 | a11y-full-part3 | no: error: PDF/UA-1 error: missing alt text | – | – | – | – | – | – | – | – | – |
| pandoc-typst | best-effort-ua1 | a11y-common | yes | pass | fail (10 rules) | ua1 | ua1: pass | Ardleigh Grid operations handbook, March | yes | 0 / 0 | 0 | none |
| pandoc-typst | best-effort-ua1 | a11y-feature-arabic | yes | pass | fail (6 rules) | ua1 | ua1: pass | Customer notice in Arabic | yes | 0 / 0 | 0 | arabic_text, bookmarks |
| pandoc-typst | best-effort-ua1 | a11y-feature-callouts | yes | pass | fail (8 rules) | ua1 | ua1: pass | Callouts | yes | 0 / 0 | 0 | none |
| pandoc-typst | best-effort-ua1 | a11y-feature-cjk | yes | pass | fail (6 rules) | ua1 | ua1: pass | Customer notices in Chinese, Japanese an | yes | 0 / 0 | 0 | none |
| pandoc-typst | best-effort-ua1 | a11y-feature-devanagari | yes | pass | fail (6 rules) | ua1 | ua1: pass | Customer notice in Hindi | yes | 0 / 0 | 0 | devanagari_text |
| pandoc-typst | best-effort-ua1 | a11y-feature-header-footer | yes | pass | fail (7 rules) | ua1 | ua1: pass | Running header and page numbers | yes | 0 / 0 | 0 | none |
| pandoc-typst | best-effort-ua1 | a11y-feature-longtable | yes | pass | fail (6 rules) | ua1 | ua1: pass | Regional fitting log, January to March 2 | yes | 0 / 0 | 0 | none |
| pandoc-typst | best-effort-ua1 | a11y-feature-math | no: error: PDF/UA-1 error: missing alt text | – | – | – | – | – | – | – | – | – |
| pandoc-typst | best-effort-ua1 | a11y-feature-mermaid | yes | pass | fail (7 rules) | ua1 | ua1: pass | Ardleigh Grid diagrams | yes | 8 / 8 | 0 | none |
| pandoc-typst | best-effort-ua1 | a11y-feature-toc | yes | pass | fail (7 rules) | ua1 | ua1: pass | Ardleigh Grid procedures | yes | 0 / 0 | 0 | none |
| pandoc-weasyprint | best-effort | a11y-full | yes | fail (5 rules) | fail (6 rules) | ua2 | ua2: fail (6 rules) | Ardleigh Grid operations handbook, March | yes | 8 / 13 | 0 | arabic_text, devanagari_text, fonts_noto |
| pandoc-weasyprint | best-effort | a11y-full-part1 | yes | fail (4 rules) | fail (4 rules) | ua2 | ua2: fail (4 rules) | Ardleigh Grid operations handbook, March | yes | 4 / 4 | 0 | fonts_noto |
| pandoc-weasyprint | best-effort | a11y-full-part2 | yes | fail (4 rules) | fail (5 rules) | ua2 | ua2: fail (5 rules) | Ardleigh Grid operations handbook, March | yes | 4 / 4 | 0 | fonts_noto |
| pandoc-weasyprint | best-effort | a11y-full-part3 | yes | fail (3 rules) | fail (3 rules) | ua2 | ua2: fail (3 rules) | Ardleigh Grid operations handbook, March | yes | 0 / 5 | 0 | arabic_text, bookmarks, devanagari_text |
| pandoc-weasyprint | best-effort | a11y-common | yes | fail (4 rules) | fail (5 rules) | ua2 | ua2: fail (5 rules) | Ardleigh Grid operations handbook, March | yes | 0 / 0 | 0 | fonts_noto |
| pandoc-weasyprint | best-effort | a11y-feature-arabic | yes | fail (2 rules) | fail (2 rules) | ua2 | ua2: fail (2 rules) | 16. Customer notice in Arabic | yes | 0 / 0 | 0 | arabic_text, bookmarks |
| pandoc-weasyprint | best-effort | a11y-feature-callouts | yes | fail (2 rules) | fail (2 rules) | ua2 | ua2: fail (2 rules) | Callouts | yes | 0 / 0 | 0 | none |
| pandoc-weasyprint | best-effort | a11y-feature-cjk | yes | fail (2 rules) | fail (2 rules) | ua2 | ua2: fail (2 rules) | 17. Customer notices in Chinese, Japanes | yes | 0 / 0 | 0 | none |
| pandoc-weasyprint | best-effort | a11y-feature-devanagari | yes | fail (2 rules) | fail (2 rules) | ua2 | ua2: fail (2 rules) | 18. Customer notice in Hindi | yes | 0 / 0 | 0 | bookmarks, devanagari_text |
| pandoc-weasyprint | best-effort | a11y-feature-header-footer | yes | fail (2 rules) | fail (2 rules) | ua2 | ua2: fail (2 rules) | Running header and page numbers | yes | 0 / 0 | 0 | none |
| pandoc-weasyprint | best-effort | a11y-feature-longtable | yes | fail (2 rules) | fail (2 rules) | ua2 | ua2: fail (2 rules) | 14. Regional fitting log, January to Mar | yes | 0 / 0 | 0 | none |
| pandoc-weasyprint | best-effort | a11y-feature-math | yes | fail (3 rules) | fail (3 rules) | ua2 | ua2: fail (3 rules) | Ardleigh Grid formulas | yes | 0 / 5 | 0 | none |
| pandoc-weasyprint | best-effort | a11y-feature-mermaid | yes | fail (2 rules) | fail (2 rules) | ua2 | ua2: fail (2 rules) | Ardleigh Grid diagrams | yes | 8 / 8 | 0 | none |
| pandoc-weasyprint | best-effort | a11y-feature-toc | yes | fail (2 rules) | fail (2 rules) | ua2 | ua2: fail (2 rules) | Ardleigh Grid procedures | yes | 0 / 0 | 0 | none |

### Maths layout probe (fractions laid out on the math pages)

| Tool | Config | feature-math: fractions laid out (source \frac: 6) | math gate | full: fractions on math pages | math gate |
|---|---|---:|---|---:|---|
| chrome-print | default | 0 | fail | 0 | fail |
| chrome-print | best-effort | 6 | pass | 5 | pass |
| chrome-print | default-warm-browser | 0 | fail | 0 | fail |
| chrome-print | best-effort-warm-browser | 6 | pass | 5 | pass |
| chrome-print | best-effort-warm-page | 6 | pass | 5 | pass |
| legivel | default | 4 | pass | 3 | pass |
| legivel | untagged | 4 | pass | 3 | pass |
| md-to-pdf | default | 0 | fail | 0 | fail |
| md-to-pdf | best-effort | 6 | pass | 5 | pass |
| pandoc-typst | default | 4 | pass | 3 | pass |
| pandoc-typst | best-effort | 4 | pass | 3 | pass |
| pandoc-weasyprint | default | 0 | fail | 0 | fail |
| pandoc-weasyprint | best-effort | 6 | pass | 5 | pass |

### Per feature file (gate of the file)

| Feature file (gate) | chrome-print default | chrome-print best-effort | chrome-print default-warm-browser | chrome-print best-effort-warm-browser | chrome-print best-effort-warm-page | legivel default | legivel untagged | md-to-pdf default | md-to-pdf best-effort | pandoc-typst default | pandoc-typst best-effort | pandoc-weasyprint default | pandoc-weasyprint best-effort |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| feature-arabic.md (arabic_text) | FAIL | FAIL | FAIL | FAIL | FAIL | pass | pass | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| rtl-feature-arabic.md (arabic_page) | – | pass | – | pass | pass | pass | pass | – | pass | – | pass | – | pass |
| feature-callouts.md (callouts) | n/c | pass | n/c | pass | pass | pass | pass | n/c | pass | n/c | pass | n/c | pass |
| feature-cjk.md (cjk) | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| feature-devanagari.md (devanagari_text) | FAIL | FAIL | FAIL | FAIL | FAIL | pass | pass | FAIL | FAIL | FAIL | FAIL | FAIL | FAIL |
| feature-devanagari.md (devanagari_page) | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| feature-header-footer.md (header_footer) | n/c | pass | n/c | pass | pass | pass | pass | n/c | pass | n/c | pass | n/c | pass |
| feature-longtable.md (longtable) | FAIL | pass | FAIL | pass | pass | pass | pass | FAIL | pass | FAIL | pass | FAIL | pass |
| feature-math.md (math) | FAIL | pass | FAIL | pass | pass | pass | pass | FAIL | pass | pass | pass | FAIL | pass |
| feature-mermaid.md (mermaid) | FAIL | pass | FAIL | pass | pass | pass | pass | FAIL | pass | FAIL | pass | FAIL | pass |
| feature-toc.md (toc) | n/c | n/c | n/c | n/c | n/c | pass | pass | n/c | n/c | n/c | pass | n/c | pass |
| full.md (bookmarks) | FAIL | pass | FAIL | pass | pass | pass | pass | FAIL | pass | pass | pass | pass | pass |
| full.md (tagged) | pass | pass | pass | pass | pass | pass | FAIL | pass | pass | pass | pass | FAIL | pass |
| full.md (syntax_leak) | FAIL | pass | FAIL | pass | pass | pass | pass | FAIL | pass | pass | pass | pass | pass |
| feature-callouts.md (syntax_leak) | – | – | – | – | – | – | – | – | – | – | – | – | – |

Note: md-to-pdf best-effort: footnotes, callouts and maths come from marked extensions written by this harness (configs/md-to-pdf-best.cjs), not from published plugins; Mermaid runs through md-to-pdf's documented `script` option. The published footnote and alert plugins need marked 7 or later; md-to-pdf 5.2.5 ships marked 4.3.0. The published KaTeX plugin accepts marked 4 but needs KaTeX below 0.19.

### Text layer per script: variable vs static Noto (feature files)

| Script | Tool | Config | Recall pdftotext | Recall PyMuPDF | Recall PDFKit | Recall PDFium | Extractors at >= 98 % (of 4) | Letter error pdftotext / PyMuPDF / PDFKit / PDFium | Letter error, lines reversed (pdftotext) | Type 3 faces | Text layer | Page (RTL variant for Arabic) | Direction without markup |
|---|---|---|---:|---:|---:|---:|---:|---|---:|---:|---|---|---|
| Arabic | chrome-print | default | 33% | 10% | 8% | 8% | 0 | 0.00 / 0.69 / 0.20 / 0.74 | 0.85 | 9 | fail | not run on the variant | no |
| Arabic | chrome-print | best-effort | 33% | 10% | 8% | 8% | 0 | 0.00 / 0.69 / 0.20 / 0.74 | 0.85 | 9 | fail | pass | no |
| Arabic | chrome-print | default-warm-browser | 33% | 10% | 8% | 8% | 0 | 0.00 / 0.69 / 0.20 / 0.74 | 0.85 | 9 | fail | not run on the variant | no |
| Arabic | chrome-print | best-effort-warm-browser | 33% | 10% | 8% | 8% | 0 | 0.00 / 0.69 / 0.20 / 0.74 | 0.85 | 9 | fail | pass | no |
| Arabic | chrome-print | best-effort-warm-page | 33% | 10% | 8% | 8% | 0 | 0.00 / 0.69 / 0.20 / 0.74 | 0.85 | 9 | fail | pass | no |
| Arabic | chrome-print | best-effort-static-fonts | 30% | 12% | 8% | 8% | 0 | 0.03 / 0.70 / 0.14 / 0.74 | 0.84 | 0 | fail | pass | no |
| Arabic | legivel | default | 100% | 100% | 100% | 100% | 4 | 0.02 / 0.01 / 0.00 / 0.00 | 0.88 | 0 | pass | pass | yes |
| Arabic | legivel | untagged | 100% | 100% | 100% | 100% | 4 | 0.02 / 0.01 / 0.00 / 0.00 | 0.88 | 0 | pass | pass | yes |
| Arabic | md-to-pdf | default | 33% | 10% | 8% | 8% | 0 | 0.01 / 0.69 / 0.20 / 0.74 | 0.85 | 9 | fail | not run on the variant | no |
| Arabic | md-to-pdf | best-effort | 33% | 10% | 8% | 8% | 0 | 0.01 / 0.69 / 0.20 / 0.74 | 0.85 | 9 | fail | pass | no |
| Arabic | md-to-pdf | best-effort-static-fonts | 29% | 12% | 8% | 8% | 0 | 0.13 / 0.70 / 0.09 / 0.74 | 0.85 | 0 | fail | pass | no |
| Arabic | pandoc-typst | default | 30% | 10% | 6% | 15% | 0 | 0.56 / 0.70 / 0.17 / 0.72 | 0.86 | 0 | fail | not run on the variant | no |
| Arabic | pandoc-typst | best-effort | 27% | 10% | 6% | 18% | 0 | 0.56 / 0.70 / 0.18 / 0.73 | 0.90 | 0 | fail | pass | no |
| Arabic | pandoc-typst | best-effort-static-fonts | 27% | 10% | 6% | 18% | 0 | 0.56 / 0.70 / 0.18 / 0.73 | 0.90 | 0 | fail | pass | no |
| Arabic | pandoc-weasyprint | default | 6% | 6% | 17% | 5% | 0 | 0.35 / 0.21 / 0.29 / 0.70 | 0.83 | 0 | fail | not run on the variant | no |
| Arabic | pandoc-weasyprint | best-effort | 6% | 6% | 14% | 6% | 0 | 0.49 / 0.25 / 0.35 / 0.71 | 0.87 | 0 | fail | pass | no |
| Arabic | pandoc-weasyprint | best-effort-static-fonts | 6% | 6% | 14% | 6% | 0 | 0.49 / 0.25 / 0.35 / 0.71 | 0.87 | 0 | fail | pass | no |
| Devanagari | chrome-print | default | 99% | 97% | 64% | 60% | 1 | 0.00 / 0.01 / 0.08 / 0.00 | 0.92 | 10 | fail | pass |  |
| Devanagari | chrome-print | best-effort | 99% | 97% | 64% | 60% | 1 | 0.00 / 0.01 / 0.08 / 0.00 | 0.92 | 10 | fail | pass |  |
| Devanagari | chrome-print | default-warm-browser | 99% | 97% | 64% | 60% | 1 | 0.00 / 0.01 / 0.08 / 0.00 | 0.92 | 10 | fail | pass |  |
| Devanagari | chrome-print | best-effort-warm-browser | 99% | 97% | 64% | 60% | 1 | 0.00 / 0.01 / 0.08 / 0.00 | 0.92 | 10 | fail | pass |  |
| Devanagari | chrome-print | best-effort-warm-page | 99% | 97% | 64% | 60% | 1 | 0.00 / 0.01 / 0.08 / 0.00 | 0.92 | 10 | fail | pass |  |
| Devanagari | chrome-print | best-effort-static-fonts | 98% | 100% | 66% | 61% | 2 | 0.00 / 0.00 / 0.08 / 0.00 | 0.92 | 0 | fail | pass |  |
| Devanagari | legivel | default | 100% | 100% | 100% | 100% | 4 | 0.00 / 0.00 / 0.00 / 0.00 | 0.92 | 0 | pass | pass |  |
| Devanagari | legivel | untagged | 100% | 100% | 100% | 100% | 4 | 0.00 / 0.00 / 0.00 / 0.00 | 0.92 | 0 | pass | pass |  |
| Devanagari | md-to-pdf | default | 99% | 97% | 64% | 60% | 1 | 0.00 / 0.01 / 0.08 / 0.00 | 0.92 | 10 | fail | pass |  |
| Devanagari | md-to-pdf | best-effort | 99% | 97% | 64% | 60% | 1 | 0.00 / 0.01 / 0.08 / 0.00 | 0.92 | 10 | fail | pass |  |
| Devanagari | md-to-pdf | best-effort-static-fonts | 98% | 100% | 66% | 61% | 2 | 0.00 / 0.00 / 0.08 / 0.00 | 0.92 | 0 | fail | pass |  |
| Devanagari | pandoc-typst | default | 98% | 100% | 28% | 63% | 2 | 0.00 / 0.00 / 0.25 / 0.00 | 0.92 | 0 | fail | pass |  |
| Devanagari | pandoc-typst | best-effort | 98% | 100% | 25% | 63% | 2 | 0.03 / 0.03 / 0.28 / 0.03 | 0.92 | 0 | fail | pass |  |
| Devanagari | pandoc-typst | best-effort-static-fonts | 98% | 100% | 25% | 63% | 2 | 0.03 / 0.03 / 0.28 / 0.03 | 0.92 | 0 | fail | pass |  |
| Devanagari | pandoc-weasyprint | default | 58% | 58% | 59% | 58% | 0 | 0.13 / 0.08 / 0.13 / 0.08 | 0.88 | 0 | fail | pass |  |
| Devanagari | pandoc-weasyprint | best-effort | 61% | 62% | 62% | 61% | 0 | 0.15 / 0.10 / 0.10 / 0.10 | 0.90 | 0 | fail | pass |  |
| Devanagari | pandoc-weasyprint | best-effort-static-fonts | 61% | 62% | 62% | 61% | 0 | 0.15 / 0.10 / 0.10 / 0.10 | 0.90 | 0 | fail | pass |  |

### Cache test (legivel): fixed visible label vs fresh visible nonce

| Doc | cache-fixed-label median s (IQR) | cache-fresh-nonce median s (IQR) | Difference |
|---|---:|---:|---:|
| full | 0.0887 (0.0006) | 0.0888 (0.0005) | +0.0001 (+0.1%) |
| full-part1 | 0.0285 (0.0003) | 0.0284 (0.0004) | -0.0000 (-0.1%) |
| full-part2 | 0.0271 (0.0008) | 0.0270 (0.0008) | -0.0001 (-0.2%) |
| full-part3 | 0.0324 (0.0008) | 0.0328 (0.0004) | +0.0004 (+1.3%) |
| feature-math | 0.0135 (0.0007) | 0.0134 (0.0004) | -0.0000 (-0.3%) |
| feature-mermaid | 0.0153 (0.0010) | 0.0152 (0.0009) | -0.0001 (-0.6%) |

### Cold (full.md, N = 10; CLI tools: process start included, tool caches emptied before each run)

| Tool | Config | What is timed | Median s | IQR | Min | Max | Runs failed |
|---|---|---|---:|---:|---:|---:|---:|
| chrome-print | best-effort | process start + conversion | 1.308 | 0.014 | 1.290 | 1.331 | 0/10 |
| chrome-print | default | process start + conversion | 0.661 | 0.005 | 0.644 | 0.743 | 0/10 |
| legivel | default | first request on a just-started server | 0.117 | 0.002 | 0.116 | 0.121 | 0/10 |
| legivel | default | server start + /health + first request | 0.237 | 0.006 | 0.229 | 0.241 | 0/10 |
| md-to-pdf | best-effort | process start + conversion | 2.876 | 0.014 | 2.858 | 2.885 | 0/10 |
| md-to-pdf | default | process start + conversion | 1.728 | 0.014 | 1.332 | 1.755 | 0/10 |
| pandoc-typst | best-effort | process start + conversion | 3.912 | 0.007 | 3.891 | 3.922 | 0/10 |
| pandoc-typst | default | process start + conversion | 0.522 | 0.006 | 0.517 | 0.528 | 0/10 |
| pandoc-weasyprint | best-effort | process start + conversion | 7.311 | 0.032 | 7.289 | 7.341 | 0/10 |
| pandoc-weasyprint | default | process start + conversion | 2.553 | 0.004 | 2.550 | 2.640 | 0/10 |

Only the «server start» and «process start» rows compare like with like. The legivel first-request row leaves out the server start.

### Fonts per config (all outputs of the config)

| Tool | Config | Non-Noto faces (outputs) | Type 3 faces (max per file) | Mermaid drawn as |
|---|---|---|---:|---|
| chrome-print | default | none | 156 | source printed |
| chrome-print | best-effort | none | 163 | vector (labels are text) |
| chrome-print | default-warm-browser | none | 156 | source printed |
| chrome-print | best-effort-warm-browser | none | 163 | vector (labels are text) |
| chrome-print | best-effort-warm-page | none | 163 | vector (labels are text) |
| chrome-print | best-effort-static-fonts | none | 0 |  |
| legivel | default | none | 0 | vector (labels are text) |
| legivel | untagged | none | 0 | vector (labels are text) |
| legivel | archive | none | 0 | vector (labels are text) |
| legivel | cache-fixed-label | none | 0 | vector (labels are text) |
| legivel | cache-fresh-nonce | none | 0 | vector (labels are text) |
| md-to-pdf | default | none | 156 | source printed |
| md-to-pdf | best-effort | none | 163 | vector (labels are text) |
| md-to-pdf | best-effort-static-fonts | none | 0 |  |
| pandoc-typst | default | none | 0 | source printed |
| pandoc-typst | best-effort | none | 0 | vector (labels are text) |
| pandoc-typst | best-effort-ua1 | none | 0 |  |
| pandoc-typst | best-effort-static-fonts | none | 0 |  |
| pandoc-weasyprint | default | .LastResort (3); Arial-Unicode-MS (4) | 0 | source printed |
| pandoc-weasyprint | best-effort | .LastResort (8) | 0 | vector (labels are text) |
| pandoc-weasyprint | best-effort-static-fonts | none | 0 |  |

### Speed with run type and CPU per run (common and full)

| Tool | Config | Doc | Run type | Median wall s | Median client CPU s (user + system) | Server CPU ms per request |
|---|---|---|---|---:|---:|---:|
| chrome-print | default | common-nofootnotes | new process | 0.594 | 1.057 | – |
| chrome-print | best-effort | common-nofootnotes | new process | 0.680 | 1.186 | – |
| chrome-print | default-warm-browser | common-nofootnotes | running service | 0.171 | 0.005 | not measured |
| chrome-print | best-effort-warm-browser | common-nofootnotes | running service | 0.246 | 0.005 | not measured |
| chrome-print | best-effort-warm-page | common-nofootnotes | running service | 0.129 | 0.005 | not measured |
| legivel | default | common-nofootnotes | running service | 0.041 | 0.005 | 39.1 |
| legivel | untagged | common-nofootnotes | running service | 0.038 | 0.004 | 35.2 |
| md-to-pdf | default | common-nofootnotes | new process | 1.680 | 1.278 | – |
| md-to-pdf | best-effort | common-nofootnotes | new process | 1.687 | 1.533 | – |
| pandoc-typst | default | common-nofootnotes | new process | 0.462 | 0.450 | – |
| pandoc-typst | best-effort | common-nofootnotes | new process | 0.609 | 0.615 | – |
| pandoc-weasyprint | default | common-nofootnotes | new process | 1.714 | 1.694 | – |
| pandoc-weasyprint | best-effort | common-nofootnotes | new process | 2.603 | 2.619 | – |
| chrome-print | default | full | new process | 0.661 | 1.140 | – |
| chrome-print | best-effort | full | new process | 1.297 | 1.975 | – |
| chrome-print | default-warm-browser | full | running service | 0.231 | 0.006 | not measured |
| chrome-print | best-effort-warm-browser | full | running service | 0.846 | 0.006 | not measured |
| chrome-print | best-effort-warm-page | full | running service | 0.469 | 0.006 | not measured |
| legivel | default | full | running service | 0.089 | 0.005 | 89.1 |
| legivel | untagged | full | running service | 0.083 | 0.005 | 82.6 |
| legivel | cache-fixed-label | full | running service | 0.089 | 0.005 | 89.1 |
| legivel | cache-fresh-nonce | full | running service | 0.089 | 0.005 | 89.6 |
| md-to-pdf | default | full | new process | 1.730 | 1.368 | – |
| md-to-pdf | best-effort | full | new process | 2.880 | 2.433 | – |
| pandoc-typst | default | full | new process | 0.520 | 0.509 | – |
| pandoc-typst | best-effort | full | new process | 3.898 | 5.920 | – |
| pandoc-weasyprint | default | full | new process | 2.260 | 2.242 | – |
| pandoc-weasyprint | best-effort | full | new process | 7.069 | 9.101 | – |

### File size (kB) and what it holds

Shares come from a copy with object streams off (tools/size_breakdown.py). «gen» = the same file with object streams generated and every stream recompressed at zlib 9, a bound without changing content.

| Tool | Config | Doc | kB | gen kB | Fonts | Content | Structure tree | Images | Correctness gates failed |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| chrome-print | best-effort | a11y-common | 1256 | 530 | 24 % | 17 % | 56 % | 0 % | none |
| chrome-print | best-effort | a11y-feature-arabic | 132 | 115 | 86 % | 9 % | 4 % | 0 % | arabic_text, bookmarks |
| chrome-print | best-effort | a11y-feature-callouts | 63 | 55 | 82 % | 13 % | 4 % | 0 % | none |
| chrome-print | best-effort | a11y-feature-cjk | 416 | 238 | 97 % | 1 % | 1 % | 0 % | none |
| chrome-print | best-effort | a11y-feature-devanagari | 118 | 102 | 91 % | 6 % | 1 % | 0 % | devanagari_text |
| chrome-print | best-effort | a11y-feature-header-footer | 74 | 64 | 84 % | 9 % | 5 % | 0 % | none |
| chrome-print | best-effort | a11y-feature-longtable | 479 | 155 | 17 % | 13 % | 69 % | 0 % | none |
| chrome-print | best-effort | a11y-feature-math | 137 | 119 | 87 % | 7 % | 5 % | 0 % | none |
| chrome-print | best-effort | a11y-feature-mermaid | 483 | 383 | 33 % | 16 % | 10 % | 40 % | none |
| chrome-print | best-effort | a11y-feature-toc | 187 | 157 | 80 % | 9 % | 10 % | 0 % | none |
| chrome-print | best-effort | a11y-full | 2313 | 1275 | 42 % | 15 % | 33 % | 9 % | arabic_text, devanagari_text |
| chrome-print | best-effort | common-nofootnotes | 1221 | 512 | 24 % | 17 % | 57 % | 0 % | none |
| chrome-print | best-effort | feature-arabic | 132 | 115 | 86 % | 9 % | 4 % | 0 % | arabic_text, bookmarks |
| chrome-print | best-effort | feature-callouts | 63 | 55 | 82 % | 13 % | 4 % | 0 % | none |
| chrome-print | best-effort | feature-cjk | 417 | 238 | 97 % | 1 % | 1 % | 0 % | none |
| chrome-print | best-effort | feature-devanagari | 118 | 102 | 91 % | 6 % | 1 % | 0 % | devanagari_text |
| chrome-print | best-effort | feature-header-footer | 74 | 64 | 84 % | 9 % | 5 % | 0 % | none |
| chrome-print | best-effort | feature-longtable | 479 | 155 | 17 % | 13 % | 69 % | 0 % | none |
| chrome-print | best-effort | feature-math | 137 | 119 | 87 % | 7 % | 5 % | 0 % | none |
| chrome-print | best-effort | feature-mermaid | 483 | 383 | 33 % | 16 % | 10 % | 40 % | none |
| chrome-print | best-effort | feature-toc | 187 | 157 | 80 % | 9 % | 10 % | 0 % | none |
| chrome-print | best-effort | full | 2313 | 1275 | 42 % | 15 % | 33 % | 9 % | arabic_text, devanagari_text |
| chrome-print | default | common-nofootnotes | 1200 | 502 | 24 % | 17 % | 58 % | 0 % | bookmarks, longtable, syntax_leak |
| chrome-print | default | feature-arabic | 131 | 115 | 86 % | 9 % | 4 % | 0 % | arabic_text, bookmarks |
| chrome-print | default | feature-callouts | 44 | 38 | 88 % | 5 % | 5 % | 0 % | bookmarks |
| chrome-print | default | feature-cjk | 416 | 238 | 97 % | 1 % | 1 % | 0 % | bookmarks |
| chrome-print | default | feature-devanagari | 118 | 102 | 91 % | 6 % | 1 % | 0 % | bookmarks, devanagari_text |
| chrome-print | default | feature-header-footer | 69 | 61 | 84 % | 9 % | 5 % | 0 % | bookmarks |
| chrome-print | default | feature-longtable | 479 | 155 | 17 % | 13 % | 69 % | 0 % | bookmarks, longtable |
| chrome-print | default | feature-math | 124 | 110 | 89 % | 6 % | 4 % | 0 % | bookmarks, math |
| chrome-print | default | feature-mermaid | 114 | 101 | 85 % | 10 % | 3 % | 0 % | bookmarks, mermaid |
| chrome-print | default | feature-toc | 174 | 145 | 81 % | 7 % | 11 % | 0 % | bookmarks |
| chrome-print | default | full | 1814 | 898 | 46 % | 14 % | 39 % | 0 % | arabic_text, bookmarks, devanagari_text, longtable, math, mermaid, syntax_leak |
| legivel | default | a11y-common | 239 | 205 | 5 % | 35 % | 53 % | 0 % | none |
| legivel | default | a11y-feature-arabic | 28 | 25 | 63 % | 22 % | 8 % | 0 % | none |
| legivel | default | a11y-feature-callouts | 12 | 11 | 60 % | 13 % | 12 % | 0 % | none |
| legivel | default | a11y-feature-cjk | 77 | 71 | 91 % | 3 % | 2 % | 0 % | none |
| legivel | default | a11y-feature-devanagari | 21 | 20 | 73 % | 13 % | 4 % | 0 % | none |
| legivel | default | a11y-feature-header-footer | 14 | 13 | 46 % | 26 % | 11 % | 0 % | none |
| legivel | default | a11y-feature-longtable | 88 | 76 | 6 % | 33 % | 58 % | 0 % | none |
| legivel | default | a11y-feature-math | 59 | 50 | 39 % | 10 % | 14 % | 0 % | none |
| legivel | default | a11y-feature-mermaid | 51 | 48 | 21 % | 63 % | 8 % | 0 % | none |
| legivel | default | a11y-feature-toc | 28 | 26 | 33 % | 21 % | 29 % | 0 % | none |
| legivel | default | a11y-full | 450 | 396 | 19 % | 31 % | 40 % | 0 % | none |
| legivel | default | common-nofootnotes | 236 | 201 | 6 % | 35 % | 53 % | 0 % | none |
| legivel | default | feature-arabic | 28 | 26 | 63 % | 22 % | 8 % | 0 % | none |
| legivel | default | feature-callouts | 12 | 11 | 60 % | 13 % | 12 % | 0 % | none |
| legivel | default | feature-cjk | 77 | 71 | 91 % | 3 % | 2 % | 0 % | none |
| legivel | default | feature-devanagari | 21 | 20 | 73 % | 13 % | 4 % | 0 % | none |
| legivel | default | feature-header-footer | 14 | 13 | 46 % | 26 % | 11 % | 0 % | none |
| legivel | default | feature-longtable | 88 | 76 | 6 % | 33 % | 58 % | 0 % | none |
| legivel | default | feature-math | 59 | 50 | 39 % | 10 % | 14 % | 0 % | none |
| legivel | default | feature-mermaid | 51 | 49 | 21 % | 63 % | 8 % | 0 % | none |
| legivel | default | feature-toc | 28 | 26 | 33 % | 21 % | 29 % | 0 % | none |
| legivel | default | full | 450 | 396 | 19 % | 31 % | 40 % | 0 % | none |
| legivel | untagged | common-nofootnotes | 170 | 145 | 13 % | 75 % | 0 % | 0 % | tagged |
| legivel | untagged | feature-arabic | 27 | 25 | 70 % | 24 % | 0 % | 0 % | tagged |
| legivel | untagged | feature-callouts | 11 | 10 | 72 % | 14 % | 0 % | 0 % | tagged |
| legivel | untagged | feature-cjk | 76 | 70 | 94 % | 3 % | 0 % | 0 % | tagged |
| legivel | untagged | feature-devanagari | 21 | 20 | 78 % | 13 % | 0 % | 0 % | tagged |
| legivel | untagged | feature-header-footer | 13 | 12 | 55 % | 29 % | 0 % | 0 % | tagged |
| legivel | untagged | feature-longtable | 62 | 54 | 15 % | 78 % | 0 % | 0 % | tagged |
| legivel | untagged | feature-math | 33 | 31 | 74 % | 18 % | 0 % | 0 % | tagged |
| legivel | untagged | feature-mermaid | 49 | 46 | 23 % | 69 % | 0 % | 0 % | tagged |
| legivel | untagged | feature-toc | 23 | 21 | 52 % | 29 % | 0 % | 0 % | tagged |
| legivel | untagged | full | 342 | 306 | 35 % | 54 % | 0 % | 0 % | tagged |
| md-to-pdf | best-effort | a11y-common | 1240 | 506 | 24 % | 15 % | 58 % | 0 % | none |
| md-to-pdf | best-effort | a11y-feature-arabic | 132 | 115 | 86 % | 9 % | 4 % | 0 % | arabic_text, bookmarks |
| md-to-pdf | best-effort | a11y-feature-callouts | 58 | 50 | 90 % | 5 % | 4 % | 0 % | none |
| md-to-pdf | best-effort | a11y-feature-cjk | 416 | 238 | 97 % | 1 % | 1 % | 0 % | none |
| md-to-pdf | best-effort | a11y-feature-devanagari | 118 | 102 | 91 % | 6 % | 1 % | 0 % | devanagari_text |
| md-to-pdf | best-effort | a11y-feature-header-footer | 74 | 64 | 84 % | 9 % | 5 % | 0 % | none |
| md-to-pdf | best-effort | a11y-feature-longtable | 466 | 144 | 17 % | 11 % | 71 % | 0 % | none |
| md-to-pdf | best-effort | a11y-feature-math | 137 | 119 | 87 % | 7 % | 5 % | 0 % | none |
| md-to-pdf | best-effort | a11y-feature-mermaid | 482 | 383 | 33 % | 16 % | 10 % | 40 % | none |
| md-to-pdf | best-effort | a11y-feature-toc | 184 | 153 | 81 % | 7 % | 10 % | 0 % | none |
| md-to-pdf | best-effort | a11y-full | 2288 | 1242 | 42 % | 13 % | 34 % | 9 % | arabic_text, devanagari_text |
| md-to-pdf | best-effort | common-nofootnotes | 1217 | 495 | 24 % | 15 % | 59 % | 0 % | none |
| md-to-pdf | best-effort | feature-arabic | 132 | 115 | 86 % | 9 % | 4 % | 0 % | arabic_text, bookmarks |
| md-to-pdf | best-effort | feature-callouts | 58 | 51 | 90 % | 5 % | 4 % | 0 % | none |
| md-to-pdf | best-effort | feature-cjk | 417 | 238 | 97 % | 1 % | 1 % | 0 % | none |
| md-to-pdf | best-effort | feature-devanagari | 118 | 102 | 91 % | 6 % | 1 % | 0 % | devanagari_text |
| md-to-pdf | best-effort | feature-header-footer | 74 | 64 | 83 % | 9 % | 5 % | 0 % | none |
| md-to-pdf | best-effort | feature-longtable | 466 | 144 | 17 % | 11 % | 71 % | 0 % | none |
| md-to-pdf | best-effort | feature-math | 137 | 119 | 87 % | 7 % | 5 % | 0 % | none |
| md-to-pdf | best-effort | feature-mermaid | 483 | 383 | 33 % | 16 % | 10 % | 40 % | none |
| md-to-pdf | best-effort | feature-toc | 184 | 153 | 81 % | 7 % | 10 % | 0 % | none |
| md-to-pdf | best-effort | full | 2288 | 1243 | 42 % | 13 % | 34 % | 9 % | arabic_text, devanagari_text |
| md-to-pdf | default | common-nofootnotes | 1192 | 485 | 24 % | 15 % | 59 % | 0 % | bookmarks, longtable |
| md-to-pdf | default | feature-arabic | 131 | 115 | 87 % | 9 % | 4 % | 0 % | arabic_text, bookmarks |
| md-to-pdf | default | feature-callouts | 44 | 38 | 87 % | 5 % | 5 % | 0 % | bookmarks |
| md-to-pdf | default | feature-cjk | 416 | 238 | 97 % | 1 % | 1 % | 0 % | bookmarks |
| md-to-pdf | default | feature-devanagari | 118 | 102 | 91 % | 6 % | 1 % | 0 % | bookmarks, devanagari_text |
| md-to-pdf | default | feature-header-footer | 70 | 61 | 84 % | 9 % | 5 % | 0 % | bookmarks |
| md-to-pdf | default | feature-longtable | 457 | 138 | 18 % | 9 % | 72 % | 0 % | bookmarks, longtable |
| md-to-pdf | default | feature-math | 124 | 110 | 89 % | 6 % | 4 % | 0 % | bookmarks, math |
| md-to-pdf | default | feature-mermaid | 114 | 102 | 85 % | 10 % | 3 % | 0 % | bookmarks, mermaid |
| md-to-pdf | default | feature-toc | 173 | 145 | 81 % | 7 % | 11 % | 0 % | bookmarks |
| md-to-pdf | default | full | 1806 | 882 | 47 % | 13 % | 40 % | 0 % | arabic_text, bookmarks, devanagari_text, longtable, math, mermaid, syntax_leak |
| pandoc-typst | best-effort | common-nofootnotes | 698 | 253 | 5 % | 24 % | 57 % | 0 % | none |
| pandoc-typst | best-effort | feature-arabic | 60 | 43 | 41 % | 27 % | 14 % | 0 % | arabic_text, bookmarks |
| pandoc-typst | best-effort | feature-callouts | 17 | 13 | 58 % | 13 % | 11 % | 0 % | none |
| pandoc-typst | best-effort | feature-cjk | 84 | 75 | 81 % | 7 % | 5 % | 0 % | none |
| pandoc-typst | best-effort | feature-devanagari | 42 | 32 | 54 % | 21 % | 9 % | 0 % | devanagari_text |
| pandoc-typst | best-effort | feature-header-footer | 25 | 18 | 44 % | 24 % | 13 % | 0 % | none |
| pandoc-typst | best-effort | feature-longtable | 236 | 76 | 6 % | 19 % | 66 % | 0 % | none |
| pandoc-typst | best-effort | feature-math | 60 | 42 | 45 % | 21 % | 17 % | 0 % | none |
| pandoc-typst | best-effort | feature-mermaid | 173 | 151 | 17 % | 51 % | 3 % | 22 % | none |
| pandoc-typst | best-effort | feature-toc | 59 | 35 | 32 % | 22 % | 28 % | 0 % | none |
| pandoc-typst | best-effort | full | 1058 | 536 | 15 % | 28 % | 40 % | 4 % | arabic_text, devanagari_text |
| pandoc-typst | best-effort-ua1 | a11y-common | 717 | 258 | 5 % | 23 % | 57 % | 0 % | none |
| pandoc-typst | best-effort-ua1 | a11y-feature-arabic | 61 | 43 | 41 % | 27 % | 14 % | 0 % | arabic_text, bookmarks |
| pandoc-typst | best-effort-ua1 | a11y-feature-callouts | 17 | 14 | 57 % | 13 % | 12 % | 0 % | none |
| pandoc-typst | best-effort-ua1 | a11y-feature-cjk | 85 | 75 | 80 % | 7 % | 5 % | 0 % | none |
| pandoc-typst | best-effort-ua1 | a11y-feature-devanagari | 43 | 33 | 53 % | 21 % | 9 % | 0 % | devanagari_text |
| pandoc-typst | best-effort-ua1 | a11y-feature-header-footer | 26 | 19 | 43 % | 23 % | 14 % | 0 % | none |
| pandoc-typst | best-effort-ua1 | a11y-feature-longtable | 238 | 76 | 6 % | 19 % | 65 % | 0 % | none |
| pandoc-typst | best-effort-ua1 | a11y-feature-mermaid | 179 | 155 | 16 % | 51 % | 5 % | 21 % | none |
| pandoc-typst | best-effort-ua1 | a11y-feature-toc | 60 | 35 | 31 % | 22 % | 29 % | 0 % | none |
| pandoc-typst | default | common-nofootnotes | 580 | 182 | 6 % | 17 % | 65 % | 0 % | longtable, sentinels |
| pandoc-typst | default | feature-arabic | 56 | 41 | 44 % | 26 % | 13 % | 0 % | arabic_text, bookmarks |
| pandoc-typst | default | feature-callouts | 16 | 12 | 63 % | 9 % | 11 % | 0 % | none |
| pandoc-typst | default | feature-cjk | 77 | 71 | 86 % | 5 % | 3 % | 0 % | none |
| pandoc-typst | default | feature-devanagari | 39 | 30 | 58 % | 20 % | 7 % | 0 % | devanagari_text |
| pandoc-typst | default | feature-header-footer | 20 | 16 | 52 % | 20 % | 11 % | 0 % | none |
| pandoc-typst | default | feature-longtable | 211 | 53 | 6 % | 10 % | 75 % | 0 % | longtable, sentinels |
| pandoc-typst | default | feature-math | 48 | 35 | 55 % | 16 % | 15 % | 0 % | none |
| pandoc-typst | default | feature-mermaid | 54 | 31 | 37 % | 17 % | 33 % | 0 % | mermaid |
| pandoc-typst | default | feature-toc | 45 | 28 | 42 % | 15 % | 29 % | 0 % | none |
| pandoc-typst | default | full | 805 | 334 | 18 % | 18 % | 52 % | 0 % | arabic_text, devanagari_text, longtable, mermaid, sentinels |
| pandoc-weasyprint | best-effort | a11y-common | 368 | 367 | 4 % | 15 % | 73 % | 0 % | fonts_noto |
| pandoc-weasyprint | best-effort | a11y-feature-arabic | 35 | 35 | 58 % | 14 % | 17 % | 0 % | arabic_text, bookmarks |
| pandoc-weasyprint | best-effort | a11y-feature-callouts | 14 | 15 | 41 % | 18 % | 28 % | 0 % | none |
| pandoc-weasyprint | best-effort | a11y-feature-cjk | 343 | 343 | 93 % | 2 % | 3 % | 0 % | none |
| pandoc-weasyprint | best-effort | a11y-feature-devanagari | 30 | 31 | 63 % | 11 % | 13 % | 0 % | bookmarks, devanagari_text |
| pandoc-weasyprint | best-effort | a11y-feature-header-footer | 27 | 27 | 41 % | 18 % | 29 % | 0 % | none |
| pandoc-weasyprint | best-effort | a11y-feature-longtable | 95 | 94 | 3 % | 9 % | 86 % | 0 % | none |
| pandoc-weasyprint | best-effort | a11y-feature-math | 78 | 77 | 16 % | 10 % | 69 % | 0 % | none |
| pandoc-weasyprint | best-effort | a11y-feature-mermaid | 281 | 288 | 8 % | 64 % | 5 % | 0 % | none |
| pandoc-weasyprint | best-effort | a11y-feature-toc | 47 | 48 | 23 % | 19 % | 42 % | 0 % | none |
| pandoc-weasyprint | best-effort | a11y-full | 1049 | 1052 | 21 % | 21 % | 50 % | 0 % | arabic_text, devanagari_text, fonts_noto |
| pandoc-weasyprint | best-effort | common-nofootnotes | 360 | 359 | 4 % | 15 % | 73 % | 0 % | none |
| pandoc-weasyprint | best-effort | feature-arabic | 35 | 36 | 58 % | 14 % | 17 % | 0 % | arabic_text, bookmarks |
| pandoc-weasyprint | best-effort | feature-callouts | 14 | 15 | 41 % | 18 % | 28 % | 0 % | none |
| pandoc-weasyprint | best-effort | feature-cjk | 343 | 343 | 93 % | 2 % | 3 % | 0 % | none |
| pandoc-weasyprint | best-effort | feature-devanagari | 30 | 31 | 63 % | 12 % | 13 % | 0 % | bookmarks, devanagari_text |
| pandoc-weasyprint | best-effort | feature-header-footer | 27 | 27 | 41 % | 18 % | 29 % | 0 % | none |
| pandoc-weasyprint | best-effort | feature-longtable | 95 | 94 | 3 % | 9 % | 86 % | 0 % | none |
| pandoc-weasyprint | best-effort | feature-math | 78 | 77 | 16 % | 10 % | 69 % | 0 % | none |
| pandoc-weasyprint | best-effort | feature-mermaid | 280 | 286 | 8 % | 64 % | 4 % | 0 % | none |
| pandoc-weasyprint | best-effort | feature-toc | 47 | 48 | 23 % | 19 % | 42 % | 0 % | none |
| pandoc-weasyprint | best-effort | full | 1047 | 1050 | 21 % | 21 % | 50 % | 0 % | arabic_text, devanagari_text, fonts_noto |
| pandoc-weasyprint | default | common-nofootnotes | 120 | 121 | 25 % | 55 % | 0 % | 0 % | longtable, tagged |
| pandoc-weasyprint | default | feature-arabic | 25 | 25 | 82 % | 12 % | 0 % | 0 % | arabic_text, bookmarks, tagged |
| pandoc-weasyprint | default | feature-callouts | 10 | 10 | 81 % | 10 % | 0 % | 0 % | tagged |
| pandoc-weasyprint | default | feature-cjk | 332 | 332 | 99 % | 1 % | 0 % | 0 % | tagged |
| pandoc-weasyprint | default | feature-devanagari | 21 | 21 | 87 % | 7 % | 0 % | 0 % | bookmarks, devanagari_text, tagged |
| pandoc-weasyprint | default | feature-header-footer | 12 | 12 | 69 % | 20 % | 0 % | 0 % | tagged |
| pandoc-weasyprint | default | feature-longtable | 38 | 38 | 29 % | 63 % | 0 % | 0 % | longtable, tagged |
| pandoc-weasyprint | default | feature-math | 24 | 24 | 69 % | 21 % | 0 % | 0 % | fonts_noto, math, tagged |
| pandoc-weasyprint | default | feature-mermaid | 42 | 43 | 36 % | 16 % | 0 % | 0 % | mermaid, tagged |
| pandoc-weasyprint | default | feature-toc | 22 | 22 | 67 % | 20 % | 0 % | 0 % | tagged |
| pandoc-weasyprint | default | full | 512 | 513 | 69 % | 19 % | 0 % | 0 % | arabic_text, devanagari_text, fonts_noto, longtable, math, mermaid, tagged |

### All batches (warm, N = 20 after 3 warm-ups)

| Tool | Config | Doc | Median s | IQR | Min | Max | Runs failed | Pages | Correctness gates failed | Capability passed | Capability failed | Not configured | Peak RSS MB (median) |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---:|
| chrome-print | default | full | 0.661 | 0.017 | 0.644 | 0.679 | 0/20 | 47 | arabic_text, bookmarks, devanagari_text, longtable, math, mermaid, syntax_leak | none | none | arabic_page, callouts, toc | 491 |
| chrome-print | best-effort | full | 1.297 | 0.005 | 1.290 | 1.314 | 0/20 | 51 | arabic_text, devanagari_text | callouts | none | arabic_page, toc | 911 |
| chrome-print | default-warm-browser | full | 0.231 | 0.007 | 0.229 | 0.244 | 0/20 | 47 | arabic_text, bookmarks, devanagari_text, longtable, math, mermaid, syntax_leak | none | none | arabic_page, callouts, toc | n/a (server) |
| chrome-print | best-effort-warm-browser | full | 0.846 | 0.008 | 0.839 | 0.861 | 0/20 | 51 | arabic_text, devanagari_text | callouts | none | arabic_page, toc | n/a (server) |
| chrome-print | best-effort-warm-page | full | 0.469 | 0.012 | 0.459 | 0.493 | 0/20 | 51 | arabic_text, devanagari_text | callouts | none | arabic_page, toc | n/a (server) |
| legivel | default | full | 0.089 | 0.000 | 0.088 | 0.089 | 0/20 | 45 | none | callouts, toc | none | arabic_page | n/a (server) |
| legivel | untagged | full | 0.083 | 0.001 | 0.082 | 0.084 | 0/20 | 45 | tagged | callouts, toc | none | arabic_page | n/a (server) |
| legivel | cache-fixed-label | full | 0.089 | 0.001 | 0.087 | 0.090 | 0/20 | 45 | none | callouts, toc | none | arabic_page | n/a (server) |
| legivel | cache-fresh-nonce | full | 0.089 | 0.000 | 0.088 | 0.090 | 0/20 | 45 | none | callouts, toc | none | arabic_page | n/a (server) |
| md-to-pdf | default | full | 1.730 | 0.005 | 1.721 | 1.746 | 0/20 | 45 | arabic_text, bookmarks, devanagari_text, longtable, math, mermaid, syntax_leak | none | none | arabic_page, callouts, toc | 505 |
| md-to-pdf | best-effort | full | 2.880 | 0.006 | 2.862 | 2.884 | 0/20 | 49 | arabic_text, devanagari_text | callouts | none | arabic_page, toc | 935 |
| pandoc-typst | default | full | 0.520 | 0.003 | 0.513 | 0.534 | 0/20 | 27 | arabic_text, devanagari_text, longtable, mermaid, sentinels | none | none | arabic_page, callouts, toc | 576 |
| pandoc-typst | best-effort | full | 3.898 | 0.010 | 3.876 | 3.910 | 0/20 | 49 | arabic_text, devanagari_text | callouts, toc | none | arabic_page | 602 |
| pandoc-weasyprint | default | full | 2.260 | 0.007 | 2.252 | 2.270 | 0/20 | 47 | arabic_text, devanagari_text, fonts_noto, longtable, math, mermaid, tagged | none | none | arabic_page, callouts, toc | 867 |
| pandoc-weasyprint | best-effort | full | 7.069 | 0.022 | 7.045 | 7.131 | 0/20 | 53 | arabic_text, devanagari_text, fonts_noto | callouts, toc | none | arabic_page | 899 |
| chrome-print | best-effort | rtl-full | 1.296 | 0.004 | 1.280 | 1.313 | 0/20 | 51 | arabic_text, devanagari_text | callouts | none | toc | 911 |
| chrome-print | best-effort-warm-browser | rtl-full | 0.852 | 0.012 | 0.840 | 0.885 | 0/20 | 51 | arabic_text, devanagari_text | callouts | none | toc | n/a (server) |
| chrome-print | best-effort-warm-page | rtl-full | 0.469 | 0.014 | 0.459 | 0.495 | 0/20 | 51 | arabic_text, devanagari_text | callouts | none | toc | n/a (server) |
| legivel | default | rtl-full | 0.089 | 0.001 | 0.088 | 0.090 | 0/20 | 45 | none | callouts, toc | none |  | n/a (server) |
| legivel | untagged | rtl-full | 0.083 | 0.001 | 0.082 | 0.085 | 0/20 | 45 | tagged | callouts, toc | none |  | n/a (server) |
| md-to-pdf | best-effort | rtl-full | 2.879 | 0.012 | 2.859 | 2.883 | 0/20 | 49 | arabic_text, devanagari_text | callouts | none | toc | 935 |
| pandoc-typst | best-effort | rtl-full | 3.893 | 0.014 | 3.882 | 3.917 | 0/20 | 49 | arabic_text, devanagari_text | callouts, toc | none |  | 602 |
| pandoc-weasyprint | best-effort | rtl-full | 7.052 | 0.015 | 7.031 | 7.083 | 0/20 | 53 | arabic_text, devanagari_text, fonts_noto | callouts, toc | none |  | 899 |
| chrome-print | default | full-part1 | 0.530 | 0.004 | 0.512 | 0.537 | 0/20 | 11 | bookmarks, math, mermaid, syntax_leak | none | none | callouts, toc | 239 |
| chrome-print | best-effort | full-part1 | 0.963 | 0.004 | 0.944 | 0.966 | 0/20 | 14 | none | callouts | none | toc | 486 |
| chrome-print | default-warm-browser | full-part1 | 0.103 | 0.002 | 0.099 | 0.105 | 0/20 | 11 | bookmarks, math, mermaid, syntax_leak | none | none | callouts, toc | n/a (server) |
| chrome-print | best-effort-warm-browser | full-part1 | 0.527 | 0.003 | 0.524 | 0.536 | 0/20 | 14 | none | callouts | none | toc | n/a (server) |
| chrome-print | best-effort-warm-page | full-part1 | 0.244 | 0.008 | 0.241 | 0.259 | 0/20 | 14 | none | callouts | none | toc | n/a (server) |
| legivel | default | full-part1 | 0.028 | 0.001 | 0.027 | 0.029 | 0/20 | 11 | none | callouts, toc | none |  | n/a (server) |
| legivel | untagged | full-part1 | 0.028 | 0.003 | 0.027 | 0.035 | 0/20 | 11 | tagged | callouts, toc | none |  | n/a (server) |
| legivel | cache-fixed-label | full-part1 | 0.028 | 0.000 | 0.027 | 0.029 | 0/20 | 11 | none | callouts, toc | none |  | n/a (server) |
| legivel | cache-fresh-nonce | full-part1 | 0.028 | 0.000 | 0.026 | 0.034 | 0/20 | 11 | none | callouts, toc | none |  | n/a (server) |
| md-to-pdf | default | full-part1 | 1.615 | 0.003 | 1.610 | 1.633 | 0/20 | 11 | bookmarks, math, mermaid, syntax_leak | none | none | callouts, toc | 240 |
| md-to-pdf | best-effort | full-part1 | 1.832 | 0.014 | 1.820 | 1.847 | 0/20 | 14 | none | callouts | none | toc | 483 |
| pandoc-typst | default | full-part1 | 0.250 | 0.006 | 0.237 | 0.255 | 0/20 | 10 | mermaid | none | none | callouts, toc | 367 |
| pandoc-typst | best-effort | full-part1 | 2.032 | 0.007 | 2.026 | 2.048 | 0/20 | 12 | none | callouts, toc | none |  | 376 |
| pandoc-weasyprint | default | full-part1 | 0.956 | 0.007 | 0.946 | 0.962 | 0/20 | 11 | fonts_noto, math, mermaid, tagged | none | none | callouts, toc | 295 |
| pandoc-weasyprint | best-effort | full-part1 | 3.452 | 0.009 | 3.443 | 3.461 | 0/20 | 15 | fonts_noto | callouts, toc | none |  | 508 |
| chrome-print | default | full-part2 | 0.544 | 0.016 | 0.517 | 0.549 | 0/20 | 18 | bookmarks, mermaid, syntax_leak | none | none | callouts | 237 |
| chrome-print | best-effort | full-part2 | 0.913 | 0.003 | 0.899 | 0.929 | 0/20 | 19 | none | callouts | none |  | 667 |
| chrome-print | default-warm-browser | full-part2 | 0.118 | 0.002 | 0.116 | 0.124 | 0/20 | 18 | bookmarks, mermaid, syntax_leak | none | none | callouts | n/a (server) |
| chrome-print | best-effort-warm-browser | full-part2 | 0.483 | 0.003 | 0.479 | 0.494 | 0/20 | 19 | none | callouts | none |  | n/a (server) |
| chrome-print | best-effort-warm-page | full-part2 | 0.166 | 0.006 | 0.163 | 0.176 | 0/20 | 19 | none | callouts | none |  | n/a (server) |
| legivel | default | full-part2 | 0.027 | 0.001 | 0.026 | 0.028 | 0/20 | 16 | none | callouts | none |  | n/a (server) |
| legivel | untagged | full-part2 | 0.025 | 0.000 | 0.024 | 0.025 | 0/20 | 16 | tagged | callouts | none |  | n/a (server) |
| legivel | cache-fixed-label | full-part2 | 0.027 | 0.001 | 0.026 | 0.028 | 0/20 | 16 | none | callouts | none |  | n/a (server) |
| legivel | cache-fresh-nonce | full-part2 | 0.027 | 0.001 | 0.026 | 0.028 | 0/20 | 16 | none | callouts | none |  | n/a (server) |
| md-to-pdf | default | full-part2 | 1.646 | 0.004 | 1.624 | 1.654 | 0/20 | 17 | bookmarks, mermaid, syntax_leak | none | none | callouts | 238 |
| md-to-pdf | best-effort | full-part2 | 1.797 | 0.005 | 1.789 | 1.808 | 0/20 | 17 | none | callouts | none |  | 654 |
| pandoc-typst | default | full-part2 | 0.336 | 0.008 | 0.326 | 0.345 | 0/20 | 13 | mermaid | none | none | callouts | 415 |
| pandoc-typst | best-effort | full-part2 | 1.975 | 0.008 | 1.962 | 1.983 | 0/20 | 19 | none | callouts | none |  | 429 |
| pandoc-weasyprint | default | full-part2 | 1.264 | 0.003 | 1.261 | 1.269 | 0/20 | 18 | fonts_noto, mermaid, tagged | none | none | callouts | 271 |
| pandoc-weasyprint | best-effort | full-part2 | 3.635 | 0.010 | 3.622 | 3.789 | 0/20 | 20 | fonts_noto | callouts | none |  | 541 |
| chrome-print | default | full-part3 | 0.581 | 0.004 | 0.575 | 0.588 | 0/20 | 20 | arabic_text, bookmarks, devanagari_text, longtable, math | none | none | arabic_page | 422 |
| chrome-print | best-effort | full-part3 | 0.706 | 0.014 | 0.686 | 0.730 | 0/20 | 20 | arabic_text, devanagari_text | none | none | arabic_page | 539 |
| chrome-print | default-warm-browser | full-part3 | 0.171 | 0.005 | 0.166 | 0.178 | 0/20 | 20 | arabic_text, bookmarks, devanagari_text, longtable, math | none | none | arabic_page | n/a (server) |
| chrome-print | best-effort-warm-browser | full-part3 | 0.265 | 0.003 | 0.262 | 0.273 | 0/20 | 20 | arabic_text, devanagari_text | none | none | arabic_page | n/a (server) |
| chrome-print | best-effort-warm-page | full-part3 | 0.126 | 0.004 | 0.123 | 0.133 | 0/20 | 20 | arabic_text, devanagari_text | none | none | arabic_page | n/a (server) |
| legivel | default | full-part3 | 0.032 | 0.000 | 0.032 | 0.033 | 0/20 | 17 | none | none | none | arabic_page | n/a (server) |
| legivel | untagged | full-part3 | 0.030 | 0.001 | 0.029 | 0.031 | 0/20 | 17 | tagged | none | none | arabic_page | n/a (server) |
| legivel | cache-fixed-label | full-part3 | 0.032 | 0.001 | 0.032 | 0.034 | 0/20 | 17 | none | none | none | arabic_page | n/a (server) |
| legivel | cache-fresh-nonce | full-part3 | 0.033 | 0.000 | 0.032 | 0.037 | 0/20 | 17 | none | none | none | arabic_page | n/a (server) |
| md-to-pdf | default | full-part3 | 1.678 | 0.015 | 1.653 | 1.683 | 0/20 | 18 | arabic_text, bookmarks, devanagari_text, longtable, math | none | none | arabic_page | 445 |
| md-to-pdf | best-effort | full-part3 | 1.696 | 0.007 | 1.680 | 1.710 | 0/20 | 19 | arabic_text, devanagari_text | none | none | arabic_page | 587 |
| pandoc-typst | default | full-part3 | 0.312 | 0.005 | 0.301 | 0.320 | 0/20 | 6 | arabic_text, bookmarks, devanagari_text, longtable, sentinels | none | none | arabic_page | 306 |
| pandoc-typst | best-effort | full-part3 | 0.423 | 0.003 | 0.415 | 0.433 | 0/20 | 19 | arabic_text, devanagari_text | none | none | arabic_page | 331 |
| pandoc-weasyprint | default | full-part3 | 1.370 | 0.004 | 1.361 | 1.378 | 0/20 | 19 | arabic_text, bookmarks, devanagari_text, fonts_noto, longtable, math, tagged | none | none | arabic_page | 687 |
| pandoc-weasyprint | best-effort | full-part3 | 2.062 | 0.007 | 2.053 | 2.070 | 0/20 | 20 | arabic_text, bookmarks, devanagari_text | none | none | arabic_page | 671 |
| chrome-print | best-effort | rtl-full-part3 | 0.696 | 0.005 | 0.678 | 0.714 | 0/20 | 20 | arabic_text, devanagari_text | none | none |  | 539 |
| chrome-print | best-effort-warm-browser | rtl-full-part3 | 0.265 | 0.002 | 0.262 | 0.277 | 0/20 | 20 | arabic_text, devanagari_text | none | none |  | n/a (server) |
| chrome-print | best-effort-warm-page | rtl-full-part3 | 0.131 | 0.008 | 0.124 | 0.145 | 0/20 | 20 | arabic_text, devanagari_text | none | none |  | n/a (server) |
| legivel | default | rtl-full-part3 | 0.032 | 0.001 | 0.031 | 0.033 | 0/20 | 17 | none | none | none |  | n/a (server) |
| legivel | untagged | rtl-full-part3 | 0.030 | 0.001 | 0.029 | 0.031 | 0/20 | 17 | tagged | none | none |  | n/a (server) |
| md-to-pdf | best-effort | rtl-full-part3 | 1.697 | 0.004 | 1.681 | 1.711 | 0/20 | 19 | arabic_text, devanagari_text | none | none |  | 587 |
| pandoc-typst | best-effort | rtl-full-part3 | 0.425 | 0.005 | 0.416 | 0.436 | 0/20 | 19 | arabic_text, devanagari_text | none | none |  | 330 |
| pandoc-weasyprint | best-effort | rtl-full-part3 | 2.066 | 0.008 | 2.056 | 2.071 | 0/20 | 20 | arabic_text, bookmarks, devanagari_text | none | none |  | 671 |
| chrome-print | default | common-nofootnotes | 0.594 | 0.009 | 0.576 | 0.599 | 0/20 | 39 | bookmarks, longtable, syntax_leak | none | none |  | 280 |
| chrome-print | best-effort | common-nofootnotes | 0.680 | 0.004 | 0.665 | 0.697 | 0/20 | 40 | none | none | none |  | 374 |
| chrome-print | default-warm-browser | common-nofootnotes | 0.171 | 0.002 | 0.168 | 0.177 | 0/20 | 39 | bookmarks, longtable, syntax_leak | none | none |  | n/a (server) |
| chrome-print | best-effort-warm-browser | common-nofootnotes | 0.246 | 0.004 | 0.242 | 0.251 | 0/20 | 40 | none | none | none |  | n/a (server) |
| chrome-print | best-effort-warm-page | common-nofootnotes | 0.129 | 0.005 | 0.124 | 0.140 | 0/20 | 40 | none | none | none |  | n/a (server) |
| legivel | default | common-nofootnotes | 0.041 | 0.000 | 0.040 | 0.042 | 0/20 | 34 | none | none | none |  | n/a (server) |
| legivel | untagged | common-nofootnotes | 0.038 | 0.000 | 0.037 | 0.039 | 0/20 | 34 | tagged | none | none |  | n/a (server) |
| md-to-pdf | default | common-nofootnotes | 1.680 | 0.008 | 1.657 | 1.695 | 0/20 | 36 | bookmarks, longtable | none | none |  | 275 |
| md-to-pdf | best-effort | common-nofootnotes | 1.687 | 0.016 | 1.675 | 1.702 | 0/20 | 37 | none | none | none |  | 403 |
| pandoc-typst | default | common-nofootnotes | 0.462 | 0.005 | 0.458 | 0.474 | 0/20 | 22 | longtable, sentinels | none | none |  | 448 |
| pandoc-typst | best-effort | common-nofootnotes | 0.609 | 0.005 | 0.600 | 0.616 | 0/20 | 39 | none | none | none |  | 477 |
| pandoc-weasyprint | default | common-nofootnotes | 1.714 | 0.004 | 1.706 | 1.721 | 0/20 | 39 | longtable, tagged | none | none |  | 202 |
| pandoc-weasyprint | best-effort | common-nofootnotes | 2.603 | 0.006 | 2.597 | 2.623 | 0/20 | 41 | none | none | none |  | 494 |
| pandoc-typst | best-effort-ua1 | a11y-common | 0.629 | 0.007 | 0.619 | 0.635 | 0/20 | 39 | none | none | none |  | 491 |
| pandoc-typst | best-effort-ua1 | a11y-feature-arabic | 0.202 | 0.008 | 0.191 | 0.210 | 0/20 | 1 | arabic_text, bookmarks | none | none | arabic_page | 115 |
| pandoc-typst | best-effort-ua1 | a11y-feature-callouts | 0.203 | 0.004 | 0.193 | 0.208 | 0/20 | 1 | none | callouts | none |  | 116 |
| pandoc-typst | best-effort-ua1 | a11y-feature-cjk | 0.260 | 0.006 | 0.250 | 0.272 | 0/20 | 1 | none | none | none |  | 273 |
| pandoc-typst | best-effort-ua1 | a11y-feature-devanagari | 0.259 | 0.007 | 0.252 | 0.306 | 0/20 | 1 | devanagari_text | none | none |  | 273 |
| pandoc-typst | best-effort-ua1 | a11y-feature-header-footer | 0.215 | 0.004 | 0.208 | 0.226 | 0/20 | 2 | none | header_footer | none |  | 116 |
| pandoc-typst | best-effort-ua1 | a11y-feature-longtable | 0.316 | 0.008 | 0.311 | 0.326 | 0/20 | 15 | none | none | none |  | 124 |
| pandoc-typst | best-effort-ua1 | a11y-feature-mermaid | 3.444 | 0.009 | 3.431 | 3.455 | 0/20 | 8 | none | none | none |  | 206 |
| pandoc-typst | best-effort-ua1 | a11y-feature-toc | 0.211 | 0.006 | 0.203 | 0.259 | 0/20 | 3 | none | callouts, toc | none |  | 116 |
| pandoc-typst | best-effort-ua1 | a11y-full-part2 | 1.970 | 0.007 | 1.956 | 1.978 | 0/20 | 19 | none | callouts | none |  | 429 |
| chrome-print | default | feature-arabic | 0.494 | 0.009 | 0.481 | 0.500 | 0/20 | 1 | arabic_text, bookmarks | none | none | arabic_page | 233 |
| chrome-print | best-effort | feature-arabic | 0.574 | 0.016 | 0.555 | 0.583 | 0/20 | 1 | arabic_text, bookmarks | none | none | arabic_page | 248 |
| chrome-print | default-warm-browser | feature-arabic | 0.077 | 0.001 | 0.076 | 0.080 | 0/20 | 1 | arabic_text, bookmarks | none | none | arabic_page | n/a (server) |
| chrome-print | best-effort-warm-browser | feature-arabic | 0.151 | 0.003 | 0.150 | 0.157 | 0/20 | 1 | arabic_text, bookmarks | none | none | arabic_page | n/a (server) |
| chrome-print | best-effort-warm-page | feature-arabic | 0.038 | 0.001 | 0.037 | 0.042 | 0/20 | 1 | arabic_text, bookmarks | none | none | arabic_page | n/a (server) |
| chrome-print | best-effort-static-fonts | feature-arabic | 0.580 | 0.005 | 0.569 | 0.595 | 0/20 | 1 | arabic_text, bookmarks | none | none | arabic_page | 236 |
| legivel | default | feature-arabic | 0.013 | 0.001 | 0.012 | 0.014 | 0/20 | 1 | none | none | none | arabic_page | n/a (server) |
| legivel | untagged | feature-arabic | 0.013 | 0.001 | 0.011 | 0.014 | 0/20 | 1 | tagged | none | none | arabic_page | n/a (server) |
| md-to-pdf | default | feature-arabic | 1.597 | 0.007 | 1.383 | 1.615 | 0/20 | 1 | arabic_text, bookmarks | none | none | arabic_page | 233 |
| md-to-pdf | best-effort | feature-arabic | 1.613 | 0.015 | 1.596 | 1.617 | 0/20 | 1 | arabic_text, bookmarks | none | none | arabic_page | 309 |
| md-to-pdf | best-effort-static-fonts | feature-arabic | 1.598 | 0.010 | 1.580 | 1.618 | 0/20 | 1 | arabic_text, bookmarks | none | none | arabic_page | 327 |
| pandoc-typst | default | feature-arabic | 0.133 | 0.003 | 0.127 | 0.138 | 0/20 | 1 | arabic_text, bookmarks | none | none | arabic_page | 114 |
| pandoc-typst | best-effort | feature-arabic | 0.207 | 0.005 | 0.195 | 0.243 | 0/20 | 1 | arabic_text, bookmarks | none | none | arabic_page | 115 |
| pandoc-typst | best-effort-static-fonts | feature-arabic | 0.165 | 0.005 | 0.160 | 0.172 | 0/20 | 1 | arabic_text, bookmarks | none | none | arabic_page | 115 |
| pandoc-weasyprint | default | feature-arabic | 0.623 | 0.005 | 0.619 | 0.630 | 0/20 | 1 | arabic_text, bookmarks, tagged | none | none | arabic_page | 114 |
| pandoc-weasyprint | best-effort | feature-arabic | 1.008 | 0.005 | 1.002 | 1.018 | 0/20 | 1 | arabic_text, bookmarks | none | none | arabic_page | 344 |
| pandoc-weasyprint | best-effort-static-fonts | feature-arabic | 0.988 | 0.007 | 0.979 | 0.997 | 0/20 | 1 | arabic_text, bookmarks | none | none | arabic_page | 339 |
| chrome-print | default | feature-callouts | 0.481 | 0.018 | 0.477 | 0.500 | 0/20 | 1 | bookmarks | none | none | callouts | 231 |
| chrome-print | best-effort | feature-callouts | 0.564 | 0.005 | 0.550 | 0.580 | 0/20 | 1 | none | callouts | none |  | 238 |
| chrome-print | default-warm-browser | feature-callouts | 0.070 | 0.001 | 0.067 | 0.072 | 0/20 | 1 | bookmarks | none | none | callouts | n/a (server) |
| chrome-print | best-effort-warm-browser | feature-callouts | 0.148 | 0.003 | 0.145 | 0.152 | 0/20 | 1 | none | callouts | none |  | n/a (server) |
| chrome-print | best-effort-warm-page | feature-callouts | 0.035 | 0.001 | 0.034 | 0.037 | 0/20 | 1 | none | callouts | none |  | n/a (server) |
| legivel | default | feature-callouts | 0.009 | 0.000 | 0.008 | 0.010 | 0/20 | 1 | none | callouts | none |  | n/a (server) |
| legivel | untagged | feature-callouts | 0.011 | 0.001 | 0.011 | 0.013 | 0/20 | 1 | tagged | callouts | none |  | n/a (server) |
| md-to-pdf | default | feature-callouts | 1.595 | 0.018 | 1.575 | 1.609 | 0/20 (re-run, see below) | 1 | bookmarks | none | none | callouts | 232 |
| md-to-pdf | best-effort | feature-callouts | 1.597 | 0.013 | 1.594 | 1.616 | 0/20 | 1 | none | callouts | none |  | 299 |
| pandoc-typst | default | feature-callouts | 0.132 | 0.008 | 0.119 | 0.137 | 0/20 | 1 | none | none | none | callouts | 114 |
| pandoc-typst | best-effort | feature-callouts | 0.200 | 0.006 | 0.194 | 0.208 | 0/20 | 1 | none | callouts | none |  | 116 |
| pandoc-weasyprint | default | feature-callouts | 0.586 | 0.007 | 0.578 | 0.594 | 0/20 | 1 | tagged | none | none | callouts | 114 |
| pandoc-weasyprint | best-effort | feature-callouts | 0.945 | 0.007 | 0.938 | 0.952 | 0/20 | 1 | none | callouts | none |  | 116 |
| chrome-print | default | feature-cjk | 0.529 | 0.003 | 0.514 | 0.563 | 0/20 | 1 | bookmarks | none | none |  | 319 |
| chrome-print | best-effort | feature-cjk | 0.598 | 0.017 | 0.592 | 0.617 | 0/20 | 1 | none | none | none |  | 423 |
| chrome-print | default-warm-browser | feature-cjk | 0.111 | 0.004 | 0.108 | 0.114 | 0/20 | 1 | bookmarks | none | none |  | n/a (server) |
| chrome-print | best-effort-warm-browser | feature-cjk | 0.183 | 0.005 | 0.181 | 0.189 | 0/20 | 1 | none | none | none |  | n/a (server) |
| chrome-print | best-effort-warm-page | feature-cjk | 0.061 | 0.002 | 0.056 | 0.065 | 0/20 | 1 | none | none | none |  | n/a (server) |
| legivel | default | feature-cjk | 0.015 | 0.000 | 0.014 | 0.016 | 0/20 | 1 | none | none | none |  | n/a (server) |
| legivel | untagged | feature-cjk | 0.015 | 0.001 | 0.012 | 0.015 | 0/20 | 1 | tagged | none | none |  | n/a (server) |
| md-to-pdf | default | feature-cjk | 1.631 | 0.003 | 1.598 | 1.633 | 0/20 | 1 | bookmarks | none | none |  | 354 |
| md-to-pdf | best-effort | feature-cjk | 1.631 | 0.011 | 1.614 | 1.648 | 0/20 | 1 | none | none | none |  | 478 |
| pandoc-typst | default | feature-cjk | 0.191 | 0.005 | 0.185 | 0.196 | 0/20 | 1 | none | none | none |  | 273 |
| pandoc-typst | best-effort | feature-cjk | 0.258 | 0.005 | 0.253 | 0.265 | 0/20 | 1 | none | none | none |  | 273 |
| pandoc-weasyprint | default | feature-cjk | 0.678 | 0.006 | 0.668 | 0.682 | 0/20 | 1 | tagged | none | none |  | 582 |
| pandoc-weasyprint | best-effort | feature-cjk | 1.059 | 0.006 | 1.053 | 1.070 | 0/20 | 1 | none | none | none |  | 590 |
| chrome-print | default | feature-devanagari | 0.495 | 0.004 | 0.484 | 0.508 | 0/20 | 1 | bookmarks, devanagari_text | none | none |  | 233 |
| chrome-print | best-effort | feature-devanagari | 0.570 | 0.018 | 0.559 | 0.584 | 0/20 | 1 | devanagari_text | none | none |  | 250 |
| chrome-print | default-warm-browser | feature-devanagari | 0.079 | 0.001 | 0.078 | 0.081 | 0/20 | 1 | bookmarks, devanagari_text | none | none |  | n/a (server) |
| chrome-print | best-effort-warm-browser | feature-devanagari | 0.154 | 0.003 | 0.151 | 0.158 | 0/20 | 1 | devanagari_text | none | none |  | n/a (server) |
| chrome-print | best-effort-warm-page | feature-devanagari | 0.038 | 0.000 | 0.037 | 0.039 | 0/20 | 1 | devanagari_text | none | none |  | n/a (server) |
| chrome-print | best-effort-static-fonts | feature-devanagari | 0.578 | 0.004 | 0.569 | 0.593 | 0/20 | 1 | devanagari_text | none | none |  | 237 |
| legivel | default | feature-devanagari | 0.012 | 0.000 | 0.012 | 0.013 | 0/20 | 1 | none | none | none |  | n/a (server) |
| legivel | untagged | feature-devanagari | 0.013 | 0.001 | 0.012 | 0.014 | 0/20 | 1 | tagged | none | none |  | n/a (server) |
| md-to-pdf | default | feature-devanagari | 1.597 | 0.003 | 1.582 | 1.607 | 0/20 | 1 | bookmarks, devanagari_text | none | none |  | 234 |
| md-to-pdf | best-effort | feature-devanagari | 1.605 | 0.016 | 1.579 | 1.621 | 0/20 (re-run, see below) | 1 | devanagari_text | none | none |  | 310 |
| md-to-pdf | best-effort-static-fonts | feature-devanagari | 1.597 | 0.003 | 1.580 | 1.602 | 0/20 | 1 | devanagari_text | none | none |  | 326 |
| pandoc-typst | default | feature-devanagari | 0.187 | 0.006 | 0.178 | 0.192 | 0/20 | 1 | devanagari_text | none | none |  | 272 |
| pandoc-typst | best-effort | feature-devanagari | 0.263 | 0.007 | 0.256 | 0.271 | 0/20 | 1 | devanagari_text | none | none |  | 272 |
| pandoc-typst | best-effort-static-fonts | feature-devanagari | 0.222 | 0.003 | 0.213 | 0.236 | 0/20 | 1 | devanagari_text | none | none |  | 262 |
| pandoc-weasyprint | default | feature-devanagari | 0.621 | 0.002 | 0.615 | 0.626 | 0/20 | 1 | bookmarks, devanagari_text, tagged | none | none |  | 114 |
| pandoc-weasyprint | best-effort | feature-devanagari | 1.008 | 0.003 | 1.000 | 1.013 | 0/20 | 1 | bookmarks, devanagari_text | none | none |  | 348 |
| pandoc-weasyprint | best-effort-static-fonts | feature-devanagari | 0.981 | 0.006 | 0.970 | 0.988 | 0/20 | 1 | bookmarks, devanagari_text | none | none |  | 339 |
| chrome-print | default | feature-header-footer | 0.494 | 0.017 | 0.475 | 0.501 | 0/20 | 2 | bookmarks | none | none | header_footer | 232 |
| chrome-print | best-effort | feature-header-footer | 0.579 | 0.004 | 0.570 | 0.583 | 0/20 | 2 | none | header_footer | none |  | 251 |
| chrome-print | default-warm-browser | feature-header-footer | 0.072 | 0.001 | 0.071 | 0.074 | 0/20 | 2 | bookmarks | none | none | header_footer | n/a (server) |
| chrome-print | best-effort-warm-browser | feature-header-footer | 0.163 | 0.001 | 0.161 | 0.167 | 0/20 | 2 | none | header_footer | none |  | n/a (server) |
| chrome-print | best-effort-warm-page | feature-header-footer | 0.038 | 0.001 | 0.036 | 0.040 | 0/20 | 2 | none | header_footer | none |  | n/a (server) |
| legivel | default | feature-header-footer | 0.011 | 0.001 | 0.011 | 0.014 | 0/20 | 2 | none | header_footer | none |  | n/a (server) |
| legivel | untagged | feature-header-footer | 0.011 | 0.000 | 0.010 | 0.012 | 0/20 | 2 | tagged | header_footer | none |  | n/a (server) |
| md-to-pdf | default | feature-header-footer | 1.595 | 0.018 | 1.559 | 1.613 | 0/20 | 2 | bookmarks | none | none | header_footer | 232 |
| md-to-pdf | best-effort | feature-header-footer | 1.615 | 0.007 | 1.610 | 1.631 | 0/20 | 2 | none | header_footer | none |  | 299 |
| pandoc-typst | default | feature-header-footer | 0.131 | 0.004 | 0.129 | 0.134 | 0/20 | 2 | none | none | none | header_footer | 114 |
| pandoc-typst | best-effort | feature-header-footer | 0.215 | 0.005 | 0.208 | 0.222 | 0/20 | 2 | none | header_footer | none |  | 116 |
| pandoc-weasyprint | default | feature-header-footer | 0.597 | 0.004 | 0.591 | 0.606 | 0/20 | 2 | tagged | none | none | header_footer | 114 |
| pandoc-weasyprint | best-effort | feature-header-footer | 1.003 | 0.005 | 0.992 | 1.012 | 0/20 | 2 | none | header_footer | none |  | 345 |
| chrome-print | default | feature-longtable | 0.527 | 0.016 | 0.513 | 0.533 | 0/20 | 15 | bookmarks, longtable | none | none |  | 238 |
| chrome-print | best-effort | feature-longtable | 0.596 | 0.004 | 0.586 | 0.602 | 0/20 | 15 | none | none | none |  | 282 |
| chrome-print | default-warm-browser | feature-longtable | 0.103 | 0.002 | 0.101 | 0.109 | 0/20 | 15 | bookmarks, longtable | none | none |  | n/a (server) |
| chrome-print | best-effort-warm-browser | feature-longtable | 0.179 | 0.003 | 0.177 | 0.183 | 0/20 | 15 | none | none | none |  | n/a (server) |
| chrome-print | best-effort-warm-page | feature-longtable | 0.066 | 0.002 | 0.064 | 0.071 | 0/20 | 15 | none | none | none |  | n/a (server) |
| legivel | default | feature-longtable | 0.023 | 0.001 | 0.022 | 0.023 | 0/20 | 12 | none | none | none |  | n/a (server) |
| legivel | untagged | feature-longtable | 0.022 | 0.001 | 0.021 | 0.024 | 0/20 | 12 | tagged | none | none |  | n/a (server) |
| md-to-pdf | default | feature-longtable | 1.616 | 0.013 | 1.607 | 1.634 | 0/20 | 13 | bookmarks, longtable | none | none |  | 239 |
| md-to-pdf | best-effort | feature-longtable | 1.627 | 0.014 | 1.613 | 1.632 | 0/20 | 14 | none | none | none |  | 317 |
| pandoc-typst | default | feature-longtable | 0.224 | 0.006 | 0.216 | 0.231 | 0/20 | 3 | longtable, sentinels | none | none |  | 119 |
| pandoc-typst | best-effort | feature-longtable | 0.315 | 0.006 | 0.307 | 0.326 | 0/20 | 14 | none | none | none |  | 124 |
| pandoc-weasyprint | default | feature-longtable | 1.046 | 0.006 | 1.038 | 1.056 | 0/20 | 14 | longtable, tagged | none | none |  | 140 |
| pandoc-weasyprint | best-effort | feature-longtable | 1.481 | 0.005 | 1.474 | 1.489 | 0/20 | 14 | none | none | none |  | 147 |
| chrome-print | default | feature-math | 0.495 | 0.012 | 0.472 | 0.512 | 0/20 | 2 | bookmarks, math | none | none |  | 233 |
| chrome-print | best-effort | feature-math | 0.587 | 0.014 | 0.574 | 0.601 | 0/20 | 2 | none | none | none |  | 268 |
| chrome-print | default-warm-browser | feature-math | 0.079 | 0.002 | 0.075 | 0.081 | 0/20 | 2 | bookmarks, math | none | none |  | n/a (server) |
| chrome-print | best-effort-warm-browser | feature-math | 0.171 | 0.004 | 0.168 | 0.177 | 0/20 | 2 | none | none | none |  | n/a (server) |
| chrome-print | best-effort-warm-page | feature-math | 0.053 | 0.002 | 0.051 | 0.057 | 0/20 | 2 | none | none | none |  | n/a (server) |
| legivel | default | feature-math | 0.013 | 0.001 | 0.013 | 0.014 | 0/20 | 2 | none | none | none |  | n/a (server) |
| legivel | untagged | feature-math | 0.013 | 0.001 | 0.012 | 0.014 | 0/20 | 2 | tagged | none | none |  | n/a (server) |
| legivel | cache-fixed-label | feature-math | 0.013 | 0.001 | 0.013 | 0.015 | 0/20 | 2 | none | none | none |  | n/a (server) |
| legivel | cache-fresh-nonce | feature-math | 0.013 | 0.000 | 0.013 | 0.014 | 0/20 | 2 | none | none | none |  | n/a (server) |
| md-to-pdf | default | feature-math | 1.597 | 0.003 | 1.590 | 1.618 | 0/20 | 2 | bookmarks, math | none | none |  | 233 |
| md-to-pdf | best-effort | feature-math | 1.614 | 0.004 | 1.595 | 1.632 | 0/20 | 2 | none | none | none |  | 322 |
| pandoc-typst | default | feature-math | 0.136 | 0.003 | 0.128 | 0.146 | 0/20 | 2 | none | none | none |  | 115 |
| pandoc-typst | best-effort | feature-math | 0.212 | 0.005 | 0.207 | 0.221 | 0/20 | 2 | none | none | none |  | 117 |
| pandoc-weasyprint | default | feature-math | 0.691 | 0.005 | 0.685 | 0.697 | 0/20 | 2 | fonts_noto, math, tagged | none | none |  | 392 |
| pandoc-weasyprint | best-effort | feature-math | 1.311 | 0.005 | 1.300 | 1.326 | 0/20 | 2 | none | none | none |  | 369 |
| chrome-print | default | feature-mermaid | 0.498 | 0.005 | 0.483 | 0.515 | 0/20 | 4 | bookmarks, mermaid | none | none |  | 233 |
| chrome-print | best-effort | feature-mermaid | 1.064 | 0.002 | 1.060 | 1.079 | 0/20 | 7 | none | none | none |  | 553 |
| chrome-print | default-warm-browser | feature-mermaid | 0.080 | 0.001 | 0.078 | 0.083 | 0/20 | 4 | bookmarks, mermaid | none | none |  | n/a (server) |
| chrome-print | best-effort-warm-browser | feature-mermaid | 0.639 | 0.003 | 0.634 | 0.650 | 0/20 | 7 | none | none | none |  | n/a (server) |
| chrome-print | best-effort-warm-page | feature-mermaid | 0.299 | 0.006 | 0.295 | 0.313 | 0/20 | 7 | none | none | none |  | n/a (server) |
| legivel | default | feature-mermaid | 0.015 | 0.001 | 0.015 | 0.018 | 0/20 | 6 | none | none | none |  | n/a (server) |
| legivel | untagged | feature-mermaid | 0.015 | 0.001 | 0.014 | 0.016 | 0/20 | 6 | tagged | none | none |  | n/a (server) |
| legivel | cache-fixed-label | feature-mermaid | 0.015 | 0.001 | 0.015 | 0.017 | 0/20 | 6 | none | none | none |  | n/a (server) |
| legivel | cache-fresh-nonce | feature-mermaid | 0.015 | 0.001 | 0.015 | 0.016 | 0/20 | 6 | none | none | none |  | n/a (server) |
| md-to-pdf | default | feature-mermaid | 1.598 | 0.004 | 1.594 | 1.618 | 0/20 | 5 | bookmarks, mermaid | none | none |  | 234 |
| md-to-pdf | best-effort | feature-mermaid | 2.729 | 0.007 | 2.699 | 2.733 | 0/20 | 7 | none | none | none |  | 567 |
| pandoc-typst | default | feature-mermaid | 0.134 | 0.003 | 0.131 | 0.140 | 0/20 | 4 | mermaid | none | none |  | 114 |
| pandoc-typst | best-effort | feature-mermaid | 3.443 | 0.013 | 3.423 | 3.457 | 0/20 | 8 | none | none | none |  | 206 |
| pandoc-weasyprint | default | feature-mermaid | 0.837 | 0.005 | 0.830 | 0.847 | 0/20 | 5 | mermaid, tagged | none | none |  | 135 |
| pandoc-weasyprint | best-effort | feature-mermaid | 4.727 | 0.017 | 4.706 | 4.743 | 0/20 | 8 | none | none | none |  | 375 |
| chrome-print | default | feature-toc | 0.495 | 0.013 | 0.482 | 0.516 | 0/20 | 3 | bookmarks | none | none | callouts, toc | 234 |
| chrome-print | best-effort | feature-toc | 0.578 | 0.005 | 0.564 | 0.593 | 0/20 | 3 | none | callouts | none | toc | 278 |
| chrome-print | default-warm-browser | feature-toc | 0.081 | 0.001 | 0.079 | 0.085 | 0/20 | 3 | bookmarks | none | none | callouts, toc | n/a (server) |
| chrome-print | best-effort-warm-browser | feature-toc | 0.158 | 0.001 | 0.157 | 0.160 | 0/20 | 3 | none | callouts | none | toc | n/a (server) |
| chrome-print | best-effort-warm-page | feature-toc | 0.044 | 0.001 | 0.043 | 0.045 | 0/20 | 3 | none | callouts | none | toc | n/a (server) |
| legivel | default | feature-toc | 0.016 | 0.000 | 0.016 | 0.017 | 0/20 | 3 | none | callouts, toc | none |  | n/a (server) |
| legivel | untagged | feature-toc | 0.015 | 0.000 | 0.014 | 0.016 | 0/20 | 3 | tagged | callouts, toc | none |  | n/a (server) |
| md-to-pdf | default | feature-toc | 1.596 | 0.015 | 1.577 | 1.615 | 0/20 | 3 | bookmarks | none | none | callouts, toc | 235 |
| md-to-pdf | best-effort | feature-toc | 1.614 | 0.012 | 1.594 | 1.618 | 0/20 | 3 | none | callouts | none | toc | 318 |
| pandoc-typst | default | feature-toc | 0.137 | 0.004 | 0.133 | 0.140 | 0/20 | 2 | none | none | none | callouts, toc | 115 |
| pandoc-typst | best-effort | feature-toc | 0.210 | 0.004 | 0.205 | 0.217 | 0/20 | 3 | none | callouts, toc | none |  | 116 |
| pandoc-weasyprint | default | feature-toc | 0.647 | 0.006 | 0.639 | 0.659 | 0/20 | 3 | tagged | none | none | callouts, toc | 114 |
| pandoc-weasyprint | best-effort | feature-toc | 1.072 | 0.004 | 1.063 | 1.080 | 0/20 | 3 | none | callouts, toc | none |  | 355 |
| chrome-print | best-effort | rtl-feature-arabic | 0.564 | 0.017 | 0.559 | 0.583 | 0/20 | 1 | arabic_text, bookmarks | none | none |  | 248 |
| chrome-print | best-effort-warm-browser | rtl-feature-arabic | 0.154 | 0.004 | 0.149 | 0.167 | 0/20 | 1 | arabic_text, bookmarks | none | none |  | n/a (server) |
| chrome-print | best-effort-warm-page | rtl-feature-arabic | 0.037 | 0.000 | 0.036 | 0.038 | 0/20 | 1 | arabic_text, bookmarks | none | none |  | n/a (server) |
| chrome-print | best-effort-static-fonts | rtl-feature-arabic | 0.580 | 0.005 | 0.567 | 0.598 | 0/20 | 1 | arabic_text, bookmarks | none | none |  | 236 |
| legivel | default | rtl-feature-arabic | 0.010 | 0.000 | 0.010 | 0.011 | 0/20 | 1 | none | none | none |  | n/a (server) |
| legivel | untagged | rtl-feature-arabic | 0.012 | 0.000 | 0.010 | 0.013 | 0/20 | 1 | tagged | none | none |  | n/a (server) |
| md-to-pdf | best-effort | rtl-feature-arabic | 1.613 | 0.005 | 1.598 | 1.633 | 0/20 | 1 | arabic_text, bookmarks | none | none |  | 309 |
| md-to-pdf | best-effort-static-fonts | rtl-feature-arabic | 1.598 | 0.016 | 1.583 | 1.620 | 0/20 | 1 | arabic_text, bookmarks | none | none |  | 326 |
| pandoc-typst | best-effort | rtl-feature-arabic | 0.203 | 0.009 | 0.194 | 0.212 | 0/20 | 1 | arabic_text, bookmarks | none | none |  | 115 |
| pandoc-typst | best-effort-static-fonts | rtl-feature-arabic | 0.166 | 0.006 | 0.158 | 0.175 | 0/20 | 1 | arabic_text, bookmarks | none | none |  | 115 |
| pandoc-weasyprint | best-effort | rtl-feature-arabic | 1.016 | 0.008 | 1.010 | 1.024 | 0/20 | 1 | arabic_text, bookmarks | none | none |  | 344 |
| pandoc-weasyprint | best-effort-static-fonts | rtl-feature-arabic | 0.994 | 0.007 | 0.984 | 1.010 | 0/20 | 1 | arabic_text, bookmarks | none | none |  | 339 |

Note: md-to-pdf best-effort: footnotes, callouts and maths come from marked extensions written by this harness (configs/md-to-pdf-best.cjs), not from published plugins; Mermaid runs through md-to-pdf's documented `script` option. The published footnote and alert plugins need marked 7 or later; md-to-pdf 5.2.5 ships marked 4.3.0. The published KaTeX plugin accepts marked 4 but needs KaTeX below 0.19.

### Re-runs (run 7 rule: a failed batch runs once more in full; both attempts kept)

| Batch | Failed attempt: runs failed / runs | Re-run: runs failed / runs | Error output |
|---|---:|---:|---|
| md-to-pdf-best-effort-feature-devanagari | 1/20 | 0/20 | hyperfine-failed/md-to-pdf-best-effort-feature-devanagari-attempt1.txt |
| md-to-pdf-default-feature-callouts | 1/20 | 0/20 | hyperfine-failed/md-to-pdf-default-feature-callouts-attempt1.txt |

# Load

## Every tool on this Mac

Documents per minute / median seconds. «serial»: one tab by design. A level with any failed request shows its failure count and no times.

| Tool, setup | Run type | 1 at once | 4 at once | 8 at once |
|---|---|---:|---:|---:|
| legivel/default | running service | 1357 / 0.044 | 4517 / 0.052 | 7070 / 0.065 |
| chrome-print/best-effort-warm-page | running service, serial | 461 / 0.129 | 504 / 0.476 | 505 / 0.951 |
| chrome-print/default-concurrent | running service | 345 / 0.174 | 915 / 0.262 | 1208 / 0.396 |
| chrome-print/best-effort-concurrent | running service | 241 / 0.249 | 706 / 0.339 | 955 / 0.500 |
| pandoc-typst/default | new process | 129 / 0.464 | 422 / 0.568 | 679 / 0.705 |
| chrome-print/default | new process | 101 / 0.596 | 224 / 1.072 | 274 / 1.763 |
| pandoc-typst/best-effort | new process | 98 / 0.611 | 315 / 0.760 | 499 / 0.958 |
| chrome-print/best-effort | new process | 88 / 0.683 | 204 / 1.177 | 251 / 1.930 |
| md-to-pdf/default | new process | 36 / 1.683 | 120 / 2.017 | 201 / 2.301 |
| md-to-pdf/best-effort | new process | 36 / 1.696 | 118 / 2.042 | 187 / 2.497 |
| pandoc-weasyprint/default | new process | 35 / 1.720 | 104 / 2.308 | 165 / 2.868 |
| pandoc-weasyprint/best-effort | new process | 23 / 2.589 | 70 / 3.434 | 108 / 4.320 |

## CPU and memory on this Mac (untimed memory pass)

CPU per document: CLI rows `wait4` (process and children); services the per-process `ps` sum minus idle start (Chrome) or the listening process (legivel). Memory, MB of 10^6 bytes: peak tree sum (upper bound) / largest single process.

| Tool, setup | 1 at once: CPU s/doc, memory MB | 4 at once: CPU s/doc, memory MB | 8 at once: CPU s/doc, memory MB |
|---|---:|---:|---:|
| legivel/default | 0.039; 546 / 546 | 0.047; 548 / 548 | 0.057; 546 / 546 |
| chrome-print/best-effort-warm-page | 0.114; 1346 / 528 | 0.116; 1341 / 528 | 0.114; 1356 / 523 |
| chrome-print/default-concurrent | 0.248; 3662 / 263 | 0.267; 4522 / 275 | 0.290; 5826 / 312 |
| chrome-print/best-effort-concurrent | 0.356; 4532 / 359 | 0.383; 5557 / 363 | 0.435; 6989 / 362 |
| pandoc-typst/default | 0.453; 618 / 448 | 0.561; 2344 / 448 | 0.699; 4564 / 450 |
| chrome-print/default | 1.074; 1070 / 249 | 1.448; 4178 / 268 | 1.615; 8213 / 263 |
| pandoc-typst/best-effort | 0.623; 663 / 476 | 0.769; 2501 / 478 | 0.973; 4866 / 478 |
| chrome-print/best-effort | 1.190; 1166 / 362 | 1.585; 4584 / 357 | 1.805; 8508 / 362 |
| md-to-pdf/default | 1.220; 1096 / 242 | 1.538; 4172 / 255 | 1.730; 8102 / 253 |
| md-to-pdf/best-effort | 1.497; 1300 / 374 | n/a; 5050 / 393 | 2.190; 9428 / 392 |
| pandoc-weasyprint/default | 1.715; 376 / 202 | 2.295; 1388 / 202 | 2.878; 2729 / 203 |
| pandoc-weasyprint/best-effort | 2.629; 676 / 494 | 3.480; 2593 / 496 | 4.382; 5138 / 497 |

Idle services: chrome-print/default-concurrent: start CPU 0.65 s, idle tree 662.4 MB; chrome-print/best-effort-concurrent: start CPU 0.66 s, idle tree 663.9 MB; chrome-print/best-effort-warm-page: start CPU 0.97 s, idle tree 948.4 MB; legivel/default: start CPU n/a s, idle tree 261.7 MB
