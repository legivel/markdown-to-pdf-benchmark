#!/bin/sh
# Run checks.py on every PDF of a local run. Usage: check_local.sh <results-dir> <outputs-dir> [jobs]
# Output names: <outputs-dir>/<tool>/<config>-<doc>.pdf, doc = full, full-part1..3, common, feature-<name>, or
# rtl-<doc> for the right-to-left variant (source: corpus/rtl-pandoc for the Pandoc routes, corpus/rtl-html otherwise).
# Run 4: the new config names, and the PDFs are checked in parallel (default 6 jobs; run after timing only),
# one JSON line per PDF, sorted by file name into checks/checks.jsonl.
# Run 7: legivel's RTL outputs come from corpus/rtl-pandoc (`:::` fenced divs, run_local.py). To re-check run 6 or
# older outputs, where legivel got the HTML-div form, set LEGIVEL_RTL=rtl-html.
# Run 7: a11y-<doc> outputs come from the accessible variant (corpus/a11y, or corpus/a11y-pandoc for the Pandoc
# routes); A11Y_CORPUS=a11y-noformula when the run used --a11y-corpus a11y-noformula.
# CHECKS_PY=<path> runs another checks.py (an earlier run's copy) on the same PDFs, for the changelog of the checks.
here=$(cd "$(dirname "$0")" && pwd); root=$(dirname "$here"); res=$1 outs=$2 jobs=${3:-6}
mkdir -p "$res/checks/per-pdf"; out="$res/checks/checks.jsonl"
one() {
  pdf=$1
  tool=$(basename "$(dirname "$pdf")"); f=$(basename "$pdf" .pdf)
  for cfg in best-effort-static-fonts best-effort-ua1 best-effort-warm-browser best-effort-warm-page default-warm-browser \
             default-nonce-in-blocks cache-fixed-label cache-fresh-nonce untagged tagged archive best-effort default; do
    case "$f" in "$cfg"-*) name=${f#"$cfg"-}; break;; esac
  done
  base=$root/corpus
  case "$name" in a11y-*) name=${name#a11y-}; a=${A11Y_CORPUS:-a11y}; case "$tool" in pandoc-*) base=$root/corpus/$(echo "$a" | sed 's/^a11y/a11y-pandoc/');; *) base=$root/corpus/$a;; esac;; esac
  case "$name" in rtl-*) name=${name#rtl-}; case "$tool" in pandoc-*) base=$root/corpus/rtl-pandoc;; legivel) base=$root/corpus/${LEGIVEL_RTL:-rtl-pandoc};; *) base=$root/corpus/rtl-html;; esac;; esac
  case "$name" in feature-*) md="$base/features/${name#feature-}.md";; common-nofootnotes) md="$root/corpus/candidates/$name.md";; *) md="$base/$name.md";; esac
  case "$base" in "$root/corpus") variant=plain;; "$root"/corpus/a11y*) variant=a11y;; *) variant=rtl;; esac
  "$here/.venv/bin/python" "${CHECKS_PY:-$here/checks.py}" "$md" "$pdf" | sed "s/^{/{\"tool\": \"$tool\", \"config\": \"$cfg\", \"variant\": \"$variant\", /" > "$res/checks/per-pdf/$tool-$f.json"
}
if [ "${CHECK_ONE:-}" ]; then one "$CHECK_ONE"; exit; fi
ls "$outs"/*/*.pdf | xargs -P "$jobs" -I{} env CHECK_ONE={} "$0" "$res" "$outs"
cat "$res"/checks/per-pdf/*.json > "$out"
