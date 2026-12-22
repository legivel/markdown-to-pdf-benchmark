# Markdown to PDF: legivel and four free tools

This repository holds the test behind the benchmark at [legivel.com/benchmarks](https://legivel.com/benchmarks?ref=github): the scripts, the documents, the raw results and every PDF. The repository holds the test only. legivel is not open source.

legivel turns Markdown into a PDF. You can use it in a web editor, through an API, or from AI agents through its MCP server. MCP is an open standard that lets AI agents use outside tools. legivel generates the PDF in memory and never stores your Markdown or your PDFs.

We converted the same Markdown documents to PDF with legivel and four free tools: Chrome print, md-to-pdf, Pandoc + Typst and Pandoc + WeasyPrint. Chrome print is Chrome's headless print: the browser run without a window, printing the page to PDF. We ran each of the four free tools two ways: as installed, and set up with its own documented options. All tools ran on one computer with the same fonts.

Measured on 23 Nov 2026, from 18:08 to 20:20 UTC. Paid services are not compared.

## Results in short

Each category ranks the five tools on one measure. Rank 1 is best. Ties share a rank. There is no total score: the categories measure different things. How we rank, under the table, explains the setups and the terms the table uses.

| Category | legivel | Chrome print | md-to-pdf | Pandoc + Typst | Pandoc + WeasyPrint |
|---|---|---|---|---|---|
| **Pages come out right**<br>Page checks failed on full.md, text checks aside. No contents page ranks below all passed. | **1** · none | **3** · none, but no contents page | **3** · none, but no contents page | **1** · none | **5** · font of one character |
| **Features with no options set**<br>7 of the 9 feature files. The Arabic and Hindi text checks have their own rows below. A feature counts as not passed when a tool has no option for it. | **1** · 7 of 7 | **3** · 1 of 7 | **3** · 1 of 7 | **2** · 2 of 7 | **3** · 1 of 7 |
| **Small files**<br>full.md as written, tagged | **1** · 450 KB | **5** · 2,313 KB | **4** · 2,288 KB | **3** · 1,058 KB | **2** · 1,047 KB |
| **Accessibility standard**<br>Accessible documents passing the standard the tool claims (veraPDF) | **1** · PDF/UA-2: 14 of 14 | **3** · claims none | **3** · claims none | **2** · PDF/UA-1: 10 of 14 (4 refused) | **3** · PDF/UA-2: 0 of 14 |
| **First document**<br>full.md from nothing, the way a customer starts each tool: server start against process start | **1** · 0.237 s (server start) | **2** · 1.308 s (new process) | **3** · 2.876 s (new process) | **4** · 3.912 s (new process) | **5** · 7.311 s (new process) |
| **Repeated documents**<br>full.md, median of 20, each tool the way it runs: services against new processes | **1** · 0.089 s (service) | **2** · 0.469 s (service · warm page) | **3** · 2.880 s (new process) | **4** · 3.898 s (new process) | **5** · 7.069 s (new process) |
| **Throughput**<br>Documents a minute, 8 at once, speed document: services against new processes | **1** · 7,070 (service) | **2** · 955 (service) | **4** · 187 (new process) | **3** · 499 (new process) | **5** · 108 (new process) |
| **Copying Arabic text**<br>Average share of words recovered by 4 PDF readers | **1** · 100.0 % | **3** · 15.0 % | **3** · 15.0 % | **2** · 15.4 % | **5** · 7.9 % |
| **Copying Hindi text**<br>Average share of words recovered by 4 PDF readers | **1** · 100.0 % | **2** · 80.2 % | **2** · 80.2 % | **4** · 71.5 % | **5** · 61.6 % |

legivel runs with no options set. Each other tool runs with its own options, the setup that draws the most features. The row Features with no options set is the exception: there, each other tool runs as installed. The head-to-head tables also show each tool as installed. legivel and Chrome print ran as services. The other tools started a new process for each document. Throughput compares each tool the way it runs, so it sets services against new processes. legivel's figure is its server on the test computer with the plan's per-minute limit lifted. Chrome's service is our own script, a new tab per document. In the rows marked warm page, Chrome kept one tab open and reused it for every document. A pool of warm Chrome tabs was not tested. CPU time is in the head-to-head tables only, where it compares rows of the same kind. The accessibility standard row uses veraPDF, a free program that tests whether a PDF meets a standard. Copied text is the average of four PDF readers: pdftotext, PyMuPDF, macOS Preview and PDFium.

The report with charts, pages side by side and one table per tool is at [legivel.com/benchmarks](https://legivel.com/benchmarks?ref=github). The same report is here as a PDF that legivel made from Markdown: [benchmark-report.pdf](benchmark-report.pdf). Every table of the run is in [RESULTS.md](RESULTS.md).

## What is here

| Path | What it holds |
|---|---|
| [METHOD.md](METHOD.md) | The method, its limits, where legivel does not lead, the names the scripts use |
| [CHANGELOG.md](CHANGELOG.md) | Every change to the checks and the setups between runs, and whom it helps |
| [RESULTS.md](RESULTS.md) | Every table of the run, with every row that legivel.com/benchmarks summarizes |
| [benchmark-report.pdf](benchmark-report.pdf) | The report as a PDF, made with legivel from Markdown |
| `corpus/` | The 80 test documents: the handbook `full.md`, its three parts, the speed document, nine feature files, and their accessible and right-to-left copies. Ardleigh Grid is an invented company |
| `bench/` | The scripts: one conversion per tool and setup (`convert.sh`, `chrome-*.mjs`), the timed run (`run_local.py`, `run_extra.py`), the checks (`checks.py`), the tables (`summarise_*.py`), each tool's options (`configs/`) |
| `results/local13-2026-11-23/` | The raw results: every timing with every run (`hyperfine/`), every load level (`load/`, `load.jsonl`), every check per PDF (`checks/`, `checks.csv`), veraPDF results, sizes, memory, sheets of page thumbnails (`png/`), the checksums of the scripts before and after the run |
| `pdfs/` | All 297 PDFs, as `<tool>/<setup>-<document>.pdf` |

In file and row names, `best-effort` means with its own options and `default` means as installed. [Names the scripts use](#names-the-scripts-use) lists the other setups.

## Run it yourself

The four free tools run from this repository as they ran for us. We checked it from a fresh clone on the test computer: the eight conversions of the formulas file gave the published PDFs, within two bytes.

You need macOS and:

- Node, Pandoc, Typst and WeasyPrint in the versions [METHOD.md](METHOD.md) names
- the Noto fonts that [METHOD.md](METHOD.md) lists, installed for the whole computer
- hyperfine, qpdf, poppler, ImageMagick, veraPDF, and Tesseract with its Arabic and Hindi data
- a Swift compiler, for the small program that reads text through macOS Preview's library

```sh
cd bench && npm ci && (cd md-to-pdf-katex && npm ci) && cd ..
python3 -m venv bench/.venv && bench/.venv/bin/pip install -r bench/requirements.txt
mkdir -p bench/.build && swiftc -O bench/tools/pdfkit-text.swift -o bench/.build/pdfkit-text

# one PDF
bench/convert.sh pandoc-typst best-effort corpus/full.md out.pdf
# the checks on it
bench/.venv/bin/python bench/checks.py corpus/full.md out.pdf
# the timed run of one tool, then the checks and the tables
bench/.venv/bin/python bench/run_local.py my-results my-outputs --only pandoc-typst --speed-doc common-nofootnotes
bench/check_local.sh my-results my-outputs
```

`bench/run_session.sh` runs a whole session in the order we used. Two things to know before a timed run:

- The run waits until the computer is quiet: a 1-minute load of 2.0 or less (`LOAD_MAX`), for up to 600 s (`QUIET_WAIT_S`). Then it stops rather than measure a busy computer.
- `bench/post_run7.sh` also asks legivel for one PDF/A file, so it needs `LEGIVEL_API_URL`, `LEGIVEL_API_HOST` and `LEGIVEL_API_KEY`. `bench/check_local.sh` runs the checks without it.

To rebuild the tables in [RESULTS.md](RESULTS.md) from the published results, without running a tool:

```sh
ln -s pdfs outputs-local13   # the results name the PDFs by the folder of the run
bench/.venv/bin/python bench/summarise_local7.py results/local13-2026-11-23
bench/.venv/bin/python bench/summarise_load.py results/local13-2026-11-23
```

The first command writes the content of `results/local13-2026-11-23/summary-tables.md` to the terminal and rewrites `checks.csv` with the same content. The second writes the content of `load-tables.md`.

legivel is a hosted service, and its server is not published. So you cannot rerun legivel's timings: they come from a copy of its server on the test computer. You can check legivel's files. Convert the documents in `corpus/` with legivel, in the [web editor](https://legivel.com/convert?ref=github) or through the API with `bench/legivel-api.sh` and your own key, and run `bench/checks.py` on the PDFs. Times measured that way include the network.

## What is not here

- The part that starts legivel's server. `bench/tools/legivel-cold.sh` takes the start command from a variable.
- The time that legivel reports for itself in a response header. The scripts record it. The comparison uses only the time measured from outside, so the record is not published.
- Rows of the hosted service. The run also sent the load test to the hosted service over the network, for our own reference. The comparison is on one computer, so those rows and the code that sent them are removed.
- The session log and the names of our build jobs. The test computer also runs our build jobs. They were switched off for the run, and the scripts check that none runs. The results keep the computer's load and the count of other containers. Their names are removed.
- The environment file as written. `results/local13-2026-11-23/env.txt` is rewritten for this repository: the computer, the tool versions and the package versions are as recorded, and the lines about legivel's server and our account are replaced by two sentences.
- The state line of our build jobs. In `runner-log.jsonl` and `load.jsonl`, each state line is cut down to the time, the count of containers running and the load.
- The data of earlier runs. [CHANGELOG.md](CHANGELOG.md) says what changed between them.
- Local paths. In the results, temporary folders read `<tmp>`. In the PDFs, local data in the metadata is blanked in place: same size, same pages. `results/local13-2026-11-23/redaction-log.csv` lists every change, and the result files name the PDFs as `outputs-local13/...`: the same files as in `pdfs/`.

### What differs from the scripts as run

The comments of the scripts were edited for readers outside legivel. The code is the code as run, except for these lines:

| Files | What differs |
|---|---|
| `bench/chrome-lib.mjs`, `bench/run_extra.py`, `bench/run_local.py` | The prefix of temporary file names is replaced by a neutral one of the same length |
| `bench/package.json`, `bench/package-lock.json`, `bench/md-to-pdf-katex/package.json`, `bench/md-to-pdf-katex/package-lock.json` | The package name and its description |
| `bench/run_extra.py` | The part that sent the load test to the hosted service over the network is removed; the comparison does not use it |
| `bench/run_local.py`, `bench/runner-state.sh`, `bench/tools/quiet.py` | The names of our build jobs, of their log folder and of the lines they write in their logs are replaced by neutral ones |
| `bench/run_local.py` | The help text of one option, reworded |
| `bench/run_local.py`, `bench/summarise_local7.py` | In messages and table headings, «pass N» reads «run N» and internal labels are dropped |
| `bench/summarise_local7.py` | One column is removed from the cache-test table: the time the service reports for itself in a response header. Two table headings lose an internal label |
| `bench/summarise_load.py` | The table that set the server on the test computer beside the hosted service is removed; the two tables of every tool are as run |
| `bench/tools/legivel-cold.sh` | The command that starts legivel's server is replaced by the variable LEGIVEL_SERVER_CMD; the stop, the wait and the readiness poll are as run |
| `bench/tools/quiet.py` | On a computer without the container tool the quiet guard counts no build job; as run, a list that could not be read counted as busy |
| `bench/tools/redact_samples.py` | The pattern of local data names the current account instead of ours and the published prefix of temporary files; one local port number is dropped |

The freeze manifest lists the checksums of the files as run, so it does not match the edited copies. It also lists files that are not here:

| Files | Why not here |
|---|---|
| `bench/.build/pdfkit-text` | A compiled program; its source is bench/tools/pdfkit-text.swift |
| `bench/configs/fonts-static.conf` | Generated by bench/tools/fonts-static-conf.sh; it holds an absolute local path |
| `bench/run_pass8.sh`, `bench/run_pass9.sh`, `bench/run_pass10.sh`, `bench/run_pass11.sh`, `bench/run_pass12.sh`, `bench/run_pass13.sh` | The session scripts of this run and of earlier runs; they also switch our build jobs off and on and set up our test account. bench/run_session.sh gives the same steps in the same order |
| `bench/tools/legivel_cold_start.sh` | An earlier form of the first-document measurement; this run uses bench/run_local.py |
| `bench/hosted_run.py`, `bench/summarise_hosted7.py` | They time the hosted service over the network, which this comparison does not use |
| `bench/compare_passes.py`, `bench/tools/gate_diff.py` | They compare two runs; one run is published |
| `bench/run-cli.sh`, `bench/summarise.py`, `bench/summarise_local.py`, `bench/summarise_local3.py`, `bench/summarise_local4.py`, `bench/summarise_local6.py`, `bench/post_run6.sh`, `bench/recheck.sh` | Scripts of earlier runs that this run does not call |
| `bench/tools/actualtext_probe.py`, `bench/tools/alt_texts.py`, `bench/tools/native_review.py`, `bench/tools/typst_ua_attempt.sh` | One-off probes that this run does not call |

## Corrections

If you find a mistake in a tool's setup or in a number, open an issue in this repository. We answer each issue here: we apply the correction, or we decline it and give the reason. Each correction is listed with our answer and its date on [legivel.com/benchmarks](https://legivel.com/benchmarks?ref=github).

## License

See [LICENSE.md](LICENSE.md).
