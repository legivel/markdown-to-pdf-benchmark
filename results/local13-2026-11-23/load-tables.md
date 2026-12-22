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
