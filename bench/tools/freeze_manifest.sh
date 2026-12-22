#!/bin/sh
# Freeze manifest (run 7): sha256 of every harness and corpus file a timed run or its checks read, written
# before the run and hashed again after it. Same scope as run 6's freeze-manifest.sha256 (79 files), plus the files
# run 7 added (accessible corpus variant, KaTeX filter, Mermaid SVG config, tests, summariser, tools).
# Left out: node_modules and .venv (pinned by package-lock.json and the venv's own freeze in env.txt), bench/archive,
# outputs, results. Usage (from the folder root): bench/tools/freeze_manifest.sh > <file>
set -eu
{
  find bench -maxdepth 1 -type f \( -name '*.py' -o -name '*.sh' -o -name '*.mjs' -o -name '*.cjs' -o -name 'package*.json' \)
  echo bench/.build/pdfkit-text
  find bench/configs bench/fonts-static bench/tools bench/tests -type f ! -name '.DS_Store' ! -path '*/__pycache__/*'
  find bench/md-to-pdf-katex -maxdepth 1 -type f -name 'package*.json'  # md-to-pdf maths plugin
  find corpus -type f -name '*.md'
} | LC_ALL=C sort | xargs shasum -a 256
