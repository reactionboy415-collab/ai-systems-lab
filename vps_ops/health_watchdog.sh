#!/bin/bash
# VPS Health Watchdog: Cleanup logs and monitor local service port
MONITOR_PORT=8080
SERVICE_NAME="webapp"

echo "[$(date)] Starting maintenance routines..."

# 1. Vacuum journald logs older than 2 days or over 100M
journalctl --vacuum-time=2d --vacuum-size=100M

# 2. Monitor port and restart service if down
if ! ss -tulpn | grep -q ":$MONITOR_PORT "; then
  echo "[$(date)] Port $MONITOR_PORT down. Restarting $SERVICE_NAME..."
  systemctl restart "$SERVICE_NAME"
else
  echo "[$(date)] Service is healthy on port $MONITOR_PORT."
fi
