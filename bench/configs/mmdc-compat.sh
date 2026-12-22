#!/bin/sh
# mermaid-filter 1.4.7 calls mmdc with -w <width> and -f, which mermaid-cli 12 no longer accepts.
# This shim drops those two options and passes the rest to the current mmdc (best-effort config only).
here=$(cd "$(dirname "$0")/.." && pwd)
count=$#
i=0
while [ "$i" -lt "$count" ]; do
  a=$1; shift; i=$((i + 1))
  case "$a" in
    -w) shift; i=$((i + 1)) ;;
    -f) ;;
    *) set -- "$@" "$a" ;;
  esac
done
exec "$here/node_modules/.bin/mmdc" -q "$@"
