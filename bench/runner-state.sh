#!/bin/sh
# One line about our build jobs on the test computer (it also runs them): launch agents, containers, load.
agents=$(launchctl list 2>/dev/null | grep -c 'build-runner' || true)
busy=$(launchctl list 2>/dev/null | awk '/build-runner/ && $1 != "-" {n++} END {print n+0}')
containers=$( (container list 2>/dev/null || true) | tail -n +2 | grep -c . || true)
logs="${BUILD_RUNNER_LOGS:-$HOME/.local/share/build-runner/logs}"
jobs=""
for f in "$logs"/slot-*.log; do
  [ -f "$f" ] || continue
  last=$(grep -E 'job waiting|job started|job finished' "$f" | tail -1 | sed -E 's/.*(job waiting|job started[^\n]*|job finished[^\n]*).*/\1/' | cut -c1-40)
  jobs="$jobs $(basename "$f" .log)=[${last:-unknown}]"
done
load=$(sysctl -n vm.loadavg | tr -d '{}' | awk '{print $1, $2, $3}')
echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) runner_agents=$agents agents_with_pid=$busy containers_running=$containers load=$load slots:$jobs"
