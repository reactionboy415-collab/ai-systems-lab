#!/bin/bash
# VPS Maintenance: Monitor service port and rotate system logs
MONITOR_PORT=8080
SERVICE_NAME="api-gateway"
LOG_LIMIT="500M"

echo "[$(date)] Starting health check..."

# 1. Port Watchdog: Restart service if port is not listening
if ! ss -tuln | grep -q ":$MONITOR_PORT "; then
  echo "Port $MONITOR_PORT down. Restarting $SERVICE_NAME..."
  systemctl restart "$SERVICE_NAME"
fi

# 2. Journald Cleanup: Keep disk usage under control
echo "Vacuuming journald logs to $LOG_LIMIT..."
journalctl --vacuum-size="$LOG_LIMIT"

echo "[$(date)] Maintenance tasks completed."
