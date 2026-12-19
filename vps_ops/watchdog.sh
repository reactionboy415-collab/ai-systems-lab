#!/bin/bash
# VPS Maintenance: Port monitoring & Journald cleanup
PORT=8080
SERVICE="app-service"

# 1. Journald Cleanup: Keep only last 2 days of logs to save space
echo "Cleaning up system logs..."
journalctl --vacuum-time=2d

# 2. Port Monitoring: Restart service if port is not listening
if ! ss -tuln | grep -q ":$PORT "; then
    echo "[$(date)] Error: Port $PORT down. Restarting $SERVICE..." >&2
    systemctl restart "$SERVICE"
    logger "watchdog: restarted $SERVICE due to port failure"
else
    echo "[$(date)] Health check passed: $SERVICE active on $PORT"
fi
