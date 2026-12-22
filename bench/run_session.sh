#!/bin/sh
# One benchmark session, in the order the published run used. Written for this repository from our own session
# script: the steps, the seeds and the flags are the same; the parts that switch our build jobs off and on and set up
# our test account are left out (README.md, «What is not here»).
# Order: environment record -> freeze manifest -> run_local.py (timed, every phase) -> freeze manifest again ->
# run_extra.py idle + load (60 s levels, 20 s memory pass) -> post_run7.sh (checks, veraPDF, text layer, sheets, sizes,
# redaction, summary) -> summarise_load.py.
# Usage (from the folder root): bench/run_session.sh <results-dir> <outputs-dir>
# The legivel batches need LEGIVEL_API_URL (a server on this computer), LEGIVEL_API_KEY, LEGIVEL_API_HOST and, for
# the first-document rows, LEGIVEL_COLD=1, LEGIVEL_COLD_PORT and LEGIVEL_SERVER_CMD. Without a legivel server, run
# the four other tools with: bench/.venv/bin/python3 bench/run_local.py <results-dir> <outputs-dir> --only <tool>
set -eu
R=$1 O=$2
mkdir -p "$R"
export QUIET_WAIT_S=${QUIET_WAIT_S:-1200}  # the load may need minutes to settle after run_local

{
  echo "# Environment, written before the timed run $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "machine: $(sysctl -n hw.model) $(sysctl -n machdep.cpu.brand_string) $(($(sysctl -n hw.memsize) / 1073741824)) GB, macOS $(sw_vers -productVersion), $(sysctl -n hw.ncpu) cores"
  echo "run_local: seed 202611118; flags: --phase all --speed-doc common-nofootnotes"
  echo "run_extra: seed 202611108; idle; load --levels 1,4,8 --duration 60 --memory-duration 20"
  echo "quiet guard: LOAD_MAX=${LOAD_MAX:-2.0} at session start"
  echo "pandoc: $(pandoc --version | head -1)"; echo "typst: $(typst --version)"; echo "weasyprint: $(weasyprint --version)"
  echo "node: $(node --version)"; echo "hyperfine: $(hyperfine --version)"; echo "qpdf: $(qpdf --version | head -1)"
  echo "verapdf: $(verapdf --version 2>/dev/null | head -1)"
} > "$R/env.txt"

bench/tools/freeze_manifest.sh > "$R/freeze-manifest.sha256"
bench/.venv/bin/python3 bench/run_local.py "$R" "$O" --seed 202611118 --phase all --speed-doc common-nofootnotes
bench/tools/freeze_manifest.sh > "$R/freeze-manifest-after.sha256"
cmp -s "$R/freeze-manifest.sha256" "$R/freeze-manifest-after.sha256" || echo "MANIFEST CHANGED" >&2
bench/.venv/bin/python3 bench/run_extra.py "$R" "$O" --phase idle > /dev/null
bench/.venv/bin/python3 bench/run_extra.py "$R" "$O" --phase load --levels 1,4,8 --duration 60 \
  --memory-duration 20 --seed 202611108 > /dev/null
bench/post_run7.sh "$R" "$O"
bench/.venv/bin/python3 bench/summarise_load.py "$R" > /dev/null
