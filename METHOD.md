# Method

The run of 23 Nov 2026, from 18:08 to 20:20 UTC. The sections "Method", "Limits" and "Where legivel does not lead" are those of the report at [legivel.com/benchmarks](https://legivel.com/benchmarks?ref=github).

## Method

- Documents: the handbook (`full.md`, 27 to 53 pages depending on the tool), written for Ardleigh Grid, an invented company. A speed document of 22 to 41 pages, 34 in legivel. Nine files with one feature each. The documents use legivel's own syntax for the contents and the running header. The other tools get theirs through their setup.
- Tools: legivel as in production since 17 Dec 2026, 13:00 UTC. Chrome through Puppeteer 25.16.0, md-to-pdf 5.2.5, Pandoc 3.13 with Typst 0.15.1 and with WeasyPrint 70.0. The Chrome and WeasyPrint setups also used KaTeX 0.19.1. md-to-pdf's formulas used marked-katex-extension 5.1.13 with KaTeX 0.18.10. Diagrams used Mermaid 12.3.0 in Chrome and md-to-pdf. Both Pandoc routes used mermaid-filter 1.4.7 with mermaid-cli 12.2.0. veraPDF 1.30.0 checked the files.
- Two setups for each of the four free tools: as installed, and with the tool's own documented options. Some parts are written by us:
    - the formula filter on the Pandoc + WeasyPrint route
    - md-to-pdf's footnote and callout extensions, because it is not documented whether the published plugins work with md-to-pdf 5.2.5
    - Chrome's Markdown-to-HTML step, and the script that keeps Chrome running as a service
    - a small wrapper that lets mermaid-filter run the current mermaid-cli on both Pandoc routes
- legivel: a copy of legivel's server on the test computer, set up to use most of the computer's cores. Its account had the plan's per-minute limit lifted. Both are setup choices made after dry runs. Both help legivel. The method changelog in the repository lists them.
- Checks: the same automatic checks run on every page of every file. They cover contents, bookmarks, long tables, formulas, diagrams, callouts, header and footer, fonts and printed Markdown syntax. They also cover tagging and the Arabic, Hindi, Chinese, Japanese and Korean pages. Sheets of page thumbnails in the repository show every page.
- File size: sizes are in KB, and 1 KB is 1,024 bytes. Counts of smaller files compare the sizes in bytes.
- Speed: median of 20 runs after 3 warm-ups, wall clock, random order. Running services are compared with running services, and new processes with new processes. Throughput and repeated documents set services against new processes. First document sets server start against process start. Every cell says which. First document: 10 runs, each from a stopped server or a new process.
- Load: the speed document sent for 60 s at 1, 4 and 8 at once. The tables give documents a minute and the median time. CPU and memory come from a separate 20 s run. Memory is in MB, and 1 MB is 1,000,000 bytes.
- Copied text: pdftotext, PyMuPDF, macOS Preview and PDFium extract the text. Each cell is the share of the source's words recovered.

## Limits

- One computer: an Apple M6 with 32 GB and 12 cores, macOS 27.2.1, in one run. The computer was not idle: its desktop session and three other programs kept running during the test. Times on other machines differ, and so do the ratios between tools.
- The test's own work kept the computer busy between measurements. The load levels ran back to back, so each began with the computer still busy from the one before. A measurement that began on a busier computer did not come out slower: the times do not track the starting load.
- legivel's throughput is its server's rate on this computer, with the plan's per-minute limit lifted. A customer on the Scale plan is limited to 600 requests a minute and 20 at once.
- Each tool's own options are our best reading of its documentation. The tools' maintainers have not reviewed their setup.
- Two timing measurements ran twice: md-to-pdf with its own options on the Hindi file, and md-to-pdf as installed on the callouts file. In each first attempt, 1 of 20 runs failed, because md-to-pdf's own local port was already in use. Each whole measurement then ran once more, by a rule fixed before the run. In each second attempt, 0 of 20 runs failed, and that attempt is the one reported. No legivel measurement ran twice.
- No request failed in the timed load levels.
- The 166 script, document and font files were the same before and after the timed run: their checksums matched.
- First document includes the server or process start, with the operating system's file and font caches warm.
- CPU and memory compare rows of the same kind only. For the command-line tools, the totals include the small program that sent them the documents. legivel's figures count its server process only.
- Some checks were chosen after earlier runs. The method changelog in the repository lists each one and whom it helps.
- legivel ran as a copy of its server on the test computer. The hosted service runs on other hardware and adds the network, so customers' times differ from these.
- Paid services are not compared.
- The same test also ran on 13 Nov 2026 with an earlier legivel release. This run used a newer release and gives the numbers in this report. For the four other tools, this run matched that one on every page check (236 PDFs) and every veraPDF result (126). Every file size matched within 186 bytes.

## Where legivel does not lead

- Memory, measured in the load test on the speed document: one process of any other tool uses less than legivel's whole server process, 546 MB. The largest process at 8 at once, with own options:
    - Chrome print, a tab per document: 362 MB
    - Chrome print, warm page: 523 MB
    - md-to-pdf: 392 MB
    - Pandoc + Typst: 478 MB
    - Pandoc + WeasyPrint: 497 MB

    At 1 at once, Pandoc + WeasyPrint as installed uses less memory in total: 376 against 546 MB. The measures differ in kind, so the tables give no winner.
- File size, counted in bytes: Pandoc + Typst as installed is smaller as written on the formulas file (48 against 59 KB). Recompressed, Pandoc + Typst as installed is smaller on 6 of 11 documents, and fails a page check on 4 of them. The repository's size tables round to KB. There, two pairs show the same number. The Chinese, Japanese and Korean file as written: 77 KB for both, and legivel's file is smaller by 848 bytes. The same file recompressed: 71 KB for both, and the Pandoc + Typst file is smaller by 337 bytes.
- File size after recompressing: Pandoc + Typst with its own options is smaller on the formulas file (42 against 50 KB). In the repository's size tables, which round to KB, one pair shows the same number. The long table file recompressed: 76 KB for both, and legivel's file is smaller by 152 bytes.
- Untagged files: Pandoc + WeasyPrint as installed writes a smaller untagged file than legivel's untagged file on 8 of 11 documents.
- Page checks: Pandoc + Typst with its own options passes them all on full.md, as legivel does.
- PDF/UA-1: legivel claims PDF/UA-2, not PDF/UA-1. Its files fail PDF/UA-1 on 4 rules on full.md.

## Page setup and fonts

Every tool gets the same page: A4 with 20 mm margins. The four free tools are set to an 11 pt body. legivel's request sets no body size, so legivel keeps its default.

The fonts are all from the Noto family, and they are not the same faces for every tool:

| Tool | Body | Arabic | Chinese, Japanese, Korean | Hindi | Code | Formulas |
|---|---|---|---|---|---|---|
| legivel | Noto Sans | Noto Sans Arabic | Noto Sans SC, JP and KR | Noto Sans, as `pdffonts` names it | Noto Sans Mono | STIX Two Math |
| The four free tools | Noto Serif | Noto Naskh Arabic | Noto Sans CJK SC | Noto Sans Devanagari | Noto Sans Mono | KaTeX's fonts, or the tool's own math font |

legivel ran with no font option set, so it used its default faces. The four free tools read the Noto fonts installed on the computer (`bench/configs/page.css`, `bench/configs/typst-fonts.typ`). The `fonts_noto` check passes any Noto face or math font, so it does not test that two tools use the same face. Run `pdffonts` on any PDF in `pdfs/` to see its fonts.

## Names the scripts use

Setups (the second part of every file and row name):

| Name | In the report |
|---|---|
| `default` | As installed: the tool with no option beyond the page setup and the fonts. For legivel: no options set |
| `best-effort` | With its own options: every option the tool documents for the features in the documents |
| `default-warm-browser`, `best-effort-warm-browser` | Chrome print kept running by our script, a new tab per document |
| `best-effort-warm-page` | Chrome print kept running, one tab reused for every document (warm page) |
| `default-concurrent`, `best-effort-concurrent` | Chrome print as a service in the load test, a new tab per document, not queued |
| `best-effort-ua1` | Pandoc + Typst with its PDF/UA-1 option, on the accessible documents |
| `best-effort-static-fonts` | Own options with static font files instead of variable ones, on the Arabic and Hindi files |
| `untagged` | legivel with tagging switched off |
| `cache-fixed-label`, `cache-fresh-nonce` | legivel's cache test: a visible label in every diagram and formula, the same or a new one on each request |
| `archive` | legivel's PDF/A-4 option, untimed, for veraPDF |

Documents: `full` is the handbook, `full-part1` to `full-part3` its three parts, `common` the speed document with its footnotes and `common-nofootnotes` without them, `feature-<name>` the nine feature files. `a11y-` marks the accessible copies and `rtl-` the copies with the Arabic notice marked as right to left.

Checks (the scripts call them gates). The exact rules and thresholds are in the first lines of `bench/checks.py`:

| Name | In the report | What it checks |
|---|---|---|
| `toc` | contents with page numbers | The contents list names the headings with the page each one is on |
| `bookmarks` | bookmarks | The PDF outline has the headings of the source, nested the same way, each pointing at its page |
| `longtable` | long table | The header row repeats on every page of the table and no row is split across pages |
| `math` | formulas | No formula source is printed, and a fraction is laid out as a fraction |
| `mermaid` | diagrams | Each diagram is drawn and its source is not printed |
| `callouts` | callouts | Each callout is drawn and its marker is not printed |
| `header_footer` | header and footer | The running header and the page number are on the pages |
| `fonts_noto` | font of one character, fonts | Every font in the file is from the installed set |
| `syntax_leak` | printed Markdown syntax | Footnote references, fenced-div fences and task-list boxes are not printed as text |
| `sentinels` | missing text | Marker words placed through the document are all in the PDF |
| `tagged` | tagged, untagged | The PDF is tagged, names its language, and its heading tags follow the source |
| `arabic_text`, `devanagari_text` | copied Arabic and Hindi text | At least 98 % of the words come back in each of the four PDF readers |
| `arabic_page`, `devanagari_page`, `cjk` | the Arabic, Hindi, Chinese, Japanese and Korean pages | What is drawn on the page: direction, shaping, the right glyphs |

veraPDF results are reported, not checked by `checks.py`: `results/local13-2026-11-23/verapdf-ua.csv`.
