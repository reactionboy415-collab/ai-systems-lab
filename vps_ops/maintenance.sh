#!/bin/bash
set -euo pipefail

PORT=${1:-443}
SERVICE="nginx"

# Vacuum journald logs older than 2 days
journalctl --vacuum-time=2d

# Monitor port and restart service if down
if ! ss -tuln | grep -q ":$PORT "; then
  echo "[$(date)] Port $PORT offline; restarting $SERVICE"
  systemctl restart "$SERVICE"
fi

# Signal systemd watchdog if running as Type=notify
[[ -v NOTIFY_SOCKET ]] && systemd-notify WATCHDOG=1
