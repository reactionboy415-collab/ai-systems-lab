#!/bin/bash
PORT=${1:-8080}
MAX_JOURNAL_AGE="3d"

# 1. Port Monitoring
if ! ss -tuln | grep -q ":$PORT "; then
    echo "Error: Port $PORT unreachable" >&2
    exit 1
fi

# 2. Journald Maintenance
journalctl --vacuum-time=$MAX_JOURNAL_AGE --quiet

# 3. Systemd Watchdog Signal
if [[ -n "$NOTIFY_SOCKET" ]]; then
    systemd-notify --ready --status="Port $PORT OK | Journal cleaned" WATCHDOG=1
fi
