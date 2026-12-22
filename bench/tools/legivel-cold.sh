#!/bin/sh
# legivel first document: a fresh server process on this computer for every timed request, so the time is the first
# request a just-started server answers (nothing cached). The OS file cache is not purged, as for the command-line
# tools' cold runs (no sudo).
# Usage: legivel-cold.sh restart|stop
# Needs: LEGIVEL_SERVER_CMD (the command that starts a legivel server listening on $LEGIVEL_COLD_PORT; legivel's
#        server is not published, so this script cannot be rerun outside legivel), LEGIVEL_COLD_PORT,
#        LEGIVEL_API_HOST (Host header for the readiness probe), LEGIVEL_COLD_PIDFILE.
# The server is polled every LEGIVEL_COLD_POLL_S seconds (default 0.01) until it answers. Gives up after 60 s.
set -eu
: "${LEGIVEL_SERVER_CMD:?}" "${LEGIVEL_COLD_PORT:?}" "${LEGIVEL_COLD_PIDFILE:?}"
stop() {
  if [ -f "$LEGIVEL_COLD_PIDFILE" ]; then
    pid=$(cat "$LEGIVEL_COLD_PIDFILE"); kill "$pid" 2>/dev/null || true
    i=0; while kill -0 "$pid" 2>/dev/null && [ $i -lt 100 ]; do sleep 0.05; i=$((i + 1)); done
    rm -f "$LEGIVEL_COLD_PIDFILE"
  fi
}
case "$1" in
  stop) stop ;;
  restart)
    stop
    (PORT=$LEGIVEL_COLD_PORT exec sh -c "$LEGIVEL_SERVER_CMD" >/dev/null 2>&1) &
    echo $! > "$LEGIVEL_COLD_PIDFILE"
    i=0
    until curl -sf -o /dev/null -H "Host: ${LEGIVEL_API_HOST:-api.legivel.com}" "http://127.0.0.1:$LEGIVEL_COLD_PORT/health"; do
      i=$((i + 1)); [ $i -gt 6000 ] && { echo "server did not start" >&2; exit 1; }; sleep "${LEGIVEL_COLD_POLL_S:-0.01}"
    done ;;
  *) echo "usage: $0 restart|stop" >&2; exit 2 ;;
esac
