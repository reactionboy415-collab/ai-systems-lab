#!/bin/bash
# VPS Watchdog: log cleanup and port monitoring
set -euo pipefail

LOG_MAX="500M"
PORT=443
SVC="nginx"

# Maintain journald size to prevent disk pressure
journalctl --vacuum-size="$LOG_MAX"

# Check port liveness using socket statistics
if ! ss -Hltn | grep -q ":$PORT "; then
  echo "[$(date)] Port $PORT down. Restarting $SVC..."
  systemctl restart "$SVC"
else
  echo "[$(date)] Health check passed for port $PORT."
fi
