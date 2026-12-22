#!/bin/bash
set -euo pipefail

WATCH_PORT=80
UNIT_NAME="nginx"

# Check port status and restart service if missing
if ! ss -tuln | grep -q ":$WATCH_PORT "; then
    systemctl restart "$UNIT_NAME"
    echo "[$(date)] Port $WATCH_PORT unreachable; $UNIT_NAME restarted."
fi

# Maintain journald storage limit
journalctl --vacuum-time=7d --quiet

# Output health summary
uptime -p
echo "Check finished at $(date +'%Y-%m-%d %H:%M')"
