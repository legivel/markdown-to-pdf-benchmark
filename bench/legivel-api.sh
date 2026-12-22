#!/bin/sh
# legivel API client for the benchmark (client-side timings only).
# Needs LEGIVEL_API_URL and LEGIVEL_API_KEY in the environment; there are no defaults.
# Usage: legivel-api.sh <results-dir> <outputs-dir> <max-requests> <label:file.md[:runs]>...
#   Each render is POST $LEGIVEL_API_URL/v1/render with a JSON body: the Markdown with a fresh nonce
#   appended as an HTML comment (so no cache can answer a repeat), and the page setup of
#   METHOD.md (A4, 20 mm margins; the body font size cannot be set and stays the default).
#   Requests are spaced LEGIVEL_SPACING_S seconds apart (default 13, for the Free plan's 5 requests a minute;
#   0 for a local server). LEGIVEL_API_HOST, when set, is sent as the Host header (for a server on this computer).
#   The script never sends more than <max-requests> render requests in total, refused ones included.
set -eu
: "${LEGIVEL_API_URL:?set LEGIVEL_API_URL}"
: "${LEGIVEL_API_KEY:?set LEGIVEL_API_KEY}"
here=$(cd "$(dirname "$0")" && pwd)
res=$1 outdir=$2 max=$3; shift 3
mkdir -p "$res" "$outdir"
fmt="$here/configs/curl-format.txt"
log="$res/legivel-requests.csv"
[ -f "$log" ] || echo "utc,label,run,http_code,pages_header,bytes,time_namelookup,time_connect,time_appconnect,time_starttransfer,time_total,runner_state" > "$log"
sent=0

baseline() {  # network baseline: a tiny authenticated GET in the same session (spends no document)
  { curl -sS -o /dev/null -H "Authorization: Bearer $LEGIVEL_API_KEY" -w "@$fmt" "$LEGIVEL_API_URL/v1/usage"; echo; } \
    | sed "s/^/$(date -u +%Y-%m-%dT%H:%M:%SZ),baseline-usage,$1,/" >> "$res/legivel-baseline.csv"
}
[ -f "$res/legivel-baseline.csv" ] || echo "utc,label,run,http_code,size_download,time_namelookup,time_connect,time_appconnect,time_starttransfer,time_total" > "$res/legivel-baseline.csv"

for spec in "$@"; do
  label=${spec%%:*}; rest=${spec#*:}; file=${rest%%:*}; runs=1
  case "$rest" in *:*) runs=${rest#*:};; esac
  i=1
  while [ "$i" -le "$runs" ]; do
    if [ "$sent" -ge "$max" ]; then echo "request cap $max reached, skipping $label run $i" >&2; break 2; fi
    baseline "$label-$i"
    body=$(mktemp)
    python3 -c 'import json,sys,uuid; md=open(sys.argv[1],encoding="utf-8").read(); md += "\n<!-- bench-nonce: %s -->\n" % uuid.uuid4(); json.dump({"markdown": md, "page": {"size": "A4", "margin": "20mm"}}, open(sys.argv[2],"w"))' "$file" "$body"
    state=$("$here/runner-state.sh" | tr ',' ';')
    hdr=$(mktemp); out="$outdir/$label-run$i.pdf"
    timing=$(curl -sS -o "$out" -D "$hdr" -w "@$fmt" -X POST "$LEGIVEL_API_URL/v1/render" \
      ${LEGIVEL_API_HOST:+-H "Host: $LEGIVEL_API_HOST"} -H "Authorization: Bearer $LEGIVEL_API_KEY" -H "Content-Type: application/json" --data-binary "@$body" --max-time 300) || timing="000,0,0,0,0,0,0"
    sent=$((sent + 1))
    code=${timing%%,*}
    pages=$(grep -i '^x-legivel-pages:' "$hdr" | tr -d '\r' | awk '{print $2}')
    rest_t=${timing#*,}
    echo "$(date -u +%Y-%m-%dT%H:%M:%SZ),$label,$i,$code,${pages:-},$rest_t,$state" >> "$log"
    if [ "$code" != "200" ] && [ -f "$out" ]; then mv "$out" "$res/legivel-$label-run$i-response.json"; fi
    rm -f "$body" "$hdr"
    i=$((i + 1))
    sleep "${LEGIVEL_SPACING_S:-13}"
  done
done
echo "render requests sent: $sent" >&2
