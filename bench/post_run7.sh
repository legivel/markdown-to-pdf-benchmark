#!/bin/sh
# Run 7, after the timed run (analysis and untimed extras; nothing here is timed), in this order:
#   1. checks (8 workers); 2. legivel PDF/A-4 request (untimed, features.archive); 3. veraPDF (UA-1, UA-2 and each
#   file's claimed standard; every legivel file and every accessible-variant output); 4. text-layer forensics;
#   5. contact sheets; 6. file size breakdown; 7. sample redaction check on every output
#   (identifying values patched in place, copies kept, veraPDF and pixels unchanged, no local data left);
#   8. summary tables. Redaction step changed after the run-7 run (the audit of run 7); no gate or timing is affected.
# The run-6 typst_ua_attempt step is gone: run 7 times Typst UA-1 in its a11y phase. The blind native-review sheet
# is not rebuilt: no native-reader review was done.
# Usage (from the folder root): bench/post_run7.sh <results-dir> <outputs-dir>
#   legivel step needs LEGIVEL_API_URL, LEGIVEL_API_KEY, LEGIVEL_API_HOST.
set -eu
R=$1 O=$2 PY=bench/.venv/bin/python
bench/check_local.sh "$R" "$O" 8
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
python3 bench/tools/legivel-body.py --archive corpus/full.md "$tmp/body.json"
umask 077; printf 'Authorization: Bearer %s\nHost: %s\n' "$LEGIVEL_API_KEY" "$LEGIVEL_API_HOST" > "$tmp/auth"; umask 022
curl -sS --fail -o "$O/legivel/archive-full.pdf" -D "$tmp/h.txt" -H @"$tmp/auth" -H 'Content-Type: application/json' \
  --data-binary @"$tmp/body.json" "$LEGIVEL_API_URL/v1/render"
grep -i -E '^(http/|x-legivel-standards|x-legivel-warnings)' "$tmp/h.txt" | tr -d '\r' > "$R/legivel-archive-response.txt"
CHECK_ONE="$O/legivel/archive-full.pdf" bench/check_local.sh "$R" "$O"
cat "$R"/checks/per-pdf/*.json > "$R/checks/checks.jsonl"
$PY bench/tools/verapdf_ua.py "$O" "$R/verapdf-ua.csv"
set --
for pdf in "$O"/*/*-feature-arabic.pdf "$O"/*/*-feature-devanagari.pdf "$O"/*/*-rtl-feature-arabic.pdf; do
  case "$pdf" in *cache-*|*-a11y-*) continue ;; esac
  t=$(basename "$(dirname "$pdf")"); f=$(basename "$pdf" .pdf)
  case "$f" in
    *rtl-feature-arabic) case "$t" in pandoc-*) src=corpus/rtl-pandoc/features/arabic.md ;; *) src=corpus/rtl-html/features/arabic.md ;; esac ;;
    *feature-arabic) src=corpus/features/arabic.md ;;
    *) src=corpus/features/devanagari.md ;;
  esac
  set -- "$@" "$src:$pdf"
done
$PY bench/tools/text_layer_forensics.py "$R/text-layer-forensics.csv" "$@"
mkdir -p "$R/png"
for d in rtl-feature-arabic feature-arabic feature-devanagari feature-cjk feature-header-footer feature-callouts feature-math feature-mermaid; do
  $PY bench/tools/montage.py "$O" "$d" "$R/png/montage-$d.png"
done
$PY bench/tools/size_breakdown.py "$R/size-breakdown.csv" \
  $(ls "$O"/*/*.pdf | grep -E '/(default|best-effort|untagged|best-effort-ua1)-(a11y-)?(common|common-nofootnotes|full|feature-[a-z-]+)\.pdf$')
# Redacted copies are KEPT in <outputs>-redacted (the audit of run 7: run 7 wrote them to a temporary folder that the trap
# deleted). In-place, same-length patching since 10 Nov; the pixel check covers every page.
rm -rf "$O-redacted"
$PY bench/tools/redact_samples.py redact "$O" "$O-redacted" corpus > "$R/redaction.txt"
mv "$O-redacted/redaction-log.csv" "$R/redaction-log.csv"
$PY bench/tools/redact_samples.py scan "$O-redacted" >> "$R/redaction.txt" || true
$PY bench/tools/verapdf_ua.py "$O-redacted" "$R/verapdf-ua-redacted.csv" >> "$R/redaction.txt"
$PY bench/tools/redact_samples.py compare "$R/verapdf-ua.csv" "$R/verapdf-ua-redacted.csv" >> "$R/redaction.txt" || true
$PY bench/tools/redact_samples.py pixels "$O" "$O-redacted" >> "$R/redaction.txt" || true
$PY bench/summarise_local7.py "$R" > "$R/summary-tables.md"
echo post-run done
