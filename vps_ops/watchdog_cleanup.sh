#!/bin/bash
set -euo pipefail
PORT=443
SVC="nginx"

# Check if port is active; restart service if down
if ! ss -tln | grep -q ":$PORT "; then
  echo "[$(date)] Port $PORT inactive. Restarting $SVC..."
  systemctl restart "$SVC"
fi

# Clean journald logs to maintain disk space
echo "[$(date)] Vacuuming journald logs..."
journalctl --vacuum-size=500M --vacuum-time=7d

echo "System health check finished."
