# Method changelog

This file lists every change to the checks, to the setups and to the way of measuring since run 4. Each change says what triggered it, and whom it helps. Changes that hurt legivel are listed the same way as changes that help it.

The scripts call a check a "gate". They call a tool as installed `default` and a tool with its own options `best-effort`.

## The runs

| Run | Date | What it was |
|---|---|---|
| 1 | 7 Nov 2026 | A first trial. legivel was timed over the network, so its times could not be compared. Not used. |
| 2 to 5 | 7 Nov 2026 | Every tool on one computer. Each run was audited, and the next run applied the findings. |
| 6 | 9 Nov 2026 | Options for running headers, PDF/UA and a fourth PDF reader to extract the text. Audited. |
| 7 | 10 Nov 2026 | The checks were frozen before this run and have not changed since. Audited. |
| 8 | 10 Nov 2026 | Load, memory and CPU measures added. No check changed. |
| 9 to 11 | 12 Nov 2026 | Run 8 again, each time with a newer legivel release. Nothing else changed. |
| 12 | 13 Nov 2026 | Run 8 again with the legivel release in production since 13 Nov 2026, 16:24 UTC. |
| 13 | 23 Nov 2026 | Run 8 again with the legivel release of 18 Nov 2026. **This is the published run.** |

Only run 13 is in this repository. The audits were done by reviewers who did not write the scripts. Their findings are the triggers named below.

## How the effects were measured

Each set of checks ran on the same 231 PDFs, the outputs of run 6. A difference therefore comes from the checks alone, not from a tool or a setup. As a control, the checks of run 6 ran a second time on those PDFs and gave the same result on all 231.

The counts below are PDFs.

## 1. Checks, run 4 to run 6

120 check results changed on 120 of the 231 PDFs.

| Change | Trigger | Effect on legivel | Effect on the other tools | Helps or hurts legivel |
|---|---|---|---|---|
| `syntax_leak` (new): footnote references, fenced-div fences and callout markers must not be printed as text | Audit of run 4: Chrome print and md-to-pdf printed footnote syntax and no check saw it | New check. Passes on all 21 legivel PDFs whose source has such markers | Chrome print as installed fails 6. md-to-pdf as installed fails 6. Pandoc + Typst and Pandoc + WeasyPrint as installed fail 5 each (callout markers only). Every tool with its own options passes | Helps. Only other tools as installed fail it |
| `bookmarks` compared by nesting, not by absolute heading level | Audit of run 4: every tool failed on files that skip a heading level | Fail to pass on 4 PDFs | Fail to pass on 17 PDFs: Chrome print 7, Pandoc + Typst 5, md-to-pdf 3, Pandoc + WeasyPrint 2 | Neutral. The same two files, for every tool |
| Text checks (`arabic_text`, `devanagari_text`) need a fourth PDF reader, PDFium | No PDF reader built on Chrome's PDF code had been tested | No result changed: legivel already failed both checks in macOS Preview. At the time, PDFium read 0 % of legivel's Arabic words, the lowest of all tools, and 77 % of its Hindi words, the highest | No result changed: every tool already failed both checks with three readers | Hurt on Arabic and helped on Hindi at the time. In the published run legivel reads 100 % in all four readers |

## 2. Checks, run 6 to run 7

66 check results changed on 61 of the 231 PDFs.

| Change | Trigger | Effect on legivel | Effect on the other tools | Helps or hurts legivel |
|---|---|---|---|---|
| `callouts` judged on any of the five alert kinds. Before, only when the file had a NOTE | Audit of run 6: one part of the handbook has three other kinds and had no callouts check | Newly judged on that part. Passes | Newly judged on that part. Every tool with its own options passes. As installed, the tools have no option for callouts | Neutral |
| `syntax_leak`: callout markers removed, because the callouts check judges them | Audit of run 6: callout markers were charged to setups that have no option for callouts, and could count twice | No result changed | Pandoc + Typst and Pandoc + WeasyPrint as installed go from fail to pass on 6 PDFs | Hurts slightly. Two other tools as installed now pass |
| `syntax_leak`: task-list boxes `[ ]` and `[x]` added | Audit of run 6: Chrome print printed 17 task boxes on the handbook and no check saw it | None. legivel prints none | Chrome print with its own options went from pass to fail on 5 files in run 6. Its setup then got a task-list plugin, and it passes | Helped on the run-6 outputs only. Neutral since run 7 |
| `syntax_leak`: legivel now gets fenced divs (`:::`) in the right-to-left files | Audit of run 6: legivel never got its own `:::` syntax, so that marker was untested for it | A new test of legivel. It passes | None. The Pandoc setups already got it | Can only hurt legivel |
| Markers inside code are subtracted, with a unit test | Audit of run 6: this exclusion had never been exercised | None | None | Neutral |
| Page text drops invisible direction marks before every comparison, as the Arabic text checks always did | Dry run before run 7: one PDF reader writes these marks into right-to-left lines, so the bookmark check did not find an Arabic heading that is on its page | Fail to pass on 4 PDFs, on the bookmark check | None. Their Arabic page text is unreadable for the readers, so the heading is still not found | **Helps legivel only.** Found after five runs and kept: the marks are not text |

## 3. Which checks apply to a setup

Three checks (`toc`, `callouts`, `header_footer`) are judged only where a setup has an option for the feature. Otherwise the tables say "not configured". legivel is judged on all three in every setup, because the test documents use its own syntax for the contents and the running header.

| Run | Change | Trigger | Effect on legivel | Effect on the other tools |
|---|---|---|---|---|
| 6 | `header_footer` applies to every tool with its own options | Audit of run 4: header and footer options were added for every tool | None | Not configured to pass, on the header and footer file |
| 6 | `callouts` applies to md-to-pdf with its own options | An alert extension was added to its setup | None | Not configured to pass, 5 documents |
| 6 | legivel gets an `untagged` setup. Its default setup is now the tagged one, because legivel tags every PDF it makes from Markdown | A legivel release | `tagged` is judged on the default setup | None |
| 7 | None | | | |

Since run 7 the tables show these three checks apart from the others and give no "passed x of y" totals.

## 4. Setups, run 7

These are changes to how a tool is set up, not to a check. They give the other tools a fairer setup.

| Tool, setup | Change | Trigger |
|---|---|---|
| Chrome print, own options | Task lists drawn as boxes (markdown-it-task-lists 2.1.1) | Audit of run 6 |
| Chrome print, own options | The document title from the front matter goes into the HTML title | The accessible documents |
| Pandoc + WeasyPrint, own options | Formulas typeset ahead of time with KaTeX in a Pandoc filter that we wrote (`bench/tools/katex-filter.cjs`). Before: `--mathml`, which WeasyPrint cannot lay out | Audit of run 6 |
| Pandoc + WeasyPrint, own options | Pandoc's title block is hidden. It added a second top heading and broke bookmarks and tagging | Found in a trial |
| Pandoc + Typst and Pandoc + WeasyPrint, own options | Diagrams as SVG with text labels (`MERMAID_FILTER_FORMAT=svg`, `htmlLabels: false`). Before: PNG | Audit of run 6 |
| Every tool, own options | The running-header text is escaped for its target | Audit of run 6 |
| md-to-pdf, own options | Formulas through the published marked-katex-extension 5.1.13 with KaTeX 0.18.10. Before: an extension that we wrote. Its footnote and callout extensions are still written by us | Audit of run 6 |
| legivel | The right-to-left files use fenced divs (`:::`), its documented syntax. Before: the HTML form | Audit of run 6 |
| legivel | A newer legivel release draws diagrams that carry accessibility lines (`accTitle`, `accDescr`). The dry run before run 7 found that the release before it printed some of them as code | **Helps legivel only.** Fixed in legivel, not in a check |

## 5. What is reported, run 7

- Every measurement completes and keeps its error output. A failed measurement is run once more, by a rule written before the run. Both attempts are reported.
- legivel's first document with the server start included is a timed row. It can be compared with the first document of the command-line tools, which includes their process start.
- The speed document is the short document without its 11 footnotes (`corpus/candidates/common-nofootnotes.md`). With them removed, md-to-pdf as installed no longer fails the printed-syntax check, and Pandoc + WeasyPrint as installed no longer fails the font check. legivel passes every check on both forms. Removing the footnotes removes one of legivel's advantages. It does not help legivel.
- Each speed row says "new process" or "running service", and gives CPU beside the time. CPU does not compare across the two kinds.
- File size is reported per document: as written, recompressed, and by what the file holds.
- The reports lead with pages that come out right and with file size. The copied-text rows stay in every table, with all four PDF readers. **Helps legivel:** this order was chosen after six runs in which copied text was legivel's worst result.
- The formula filter on the Pandoc + WeasyPrint setup is written by us and adds a fixed cost to each of its runs. That setup also fails the font check on the handbook, because of one character: the arrow that Pandoc writes after a footnote. **Both hurt WeasyPrint.**

## 6. Run 8: new measures and setup choices

These were chosen after seven runs, so each is listed with its effect on legivel. No check changed.

- **Quiet computer.** The test computer also runs our build jobs. They are switched off for a session. The scripts wait for the computer's load to settle before the first measurement, and check before every measurement that no build job runs. Effect: less noise for every tool.
- **Load.** The speed document at 1, 4 and 8 at once, for 60 s per level. Each sender starts its next request when the last one returns. The table gives documents a minute, the median time and failures. A level with a failed request gets no rate. Chrome print gets a service of its own in two forms, written by us: a new tab per document, and one warm tab that takes one document at a time.
- **legivel's server is set up to use most of the computer's cores.** A setup choice made after dry runs of the load test. **Helps legivel:** a setup change made after seven runs.
- **The per-minute limit of legivel's plan is lifted on the test account.** At 8 at once the server passes the Scale plan's 600 requests a minute within seconds, and the plan would refuse the rest. The other tools have no such limit. **Helps legivel.** The limit is stated beside the load rows.
- **Memory, one method for every row.** The sum over a tool's processes, sampled every 0.05 s, and the largest single process. Measured in a separate 20 s pass, because sampling slows a tool. A sum counts against tools with many processes, such as Chrome, and for a server with one process, such as legivel. Both numbers are shown.
- **CPU of the Chrome service.** The CPU of every process of the service, minus the CPU of an idle start, per document.

## 7. Runs 9 to 13

Same documents, same tools and versions, same checks, same options and the same computer as run 8. Each of these runs used a newer legivel release than the run before it. Run 13 used the release of 18 Nov 2026, which was not yet in production on the day of the run. The freeze manifest of each run lists the script, document and font files with their checksums, before and after the timed part.

Faults that earlier runs found in legivel were fixed in legivel, never by changing a check. The checks they failed are the checks listed above.

## The freeze

`bench/tools/freeze_manifest.sh` writes a checksum for every script, document and font file that a run reads. It runs before the timed part and after it. In the published run the two lists are equal: `results/local13-2026-11-23/freeze-manifest.sha256`.

The checksums are those of the files as run. The scripts in this repository differ from them in their comments and in the lines that README.md lists, so their checksums differ too.
