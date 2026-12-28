#!/bin/bash
# VPS Health Monitor: Manages log bloat and service availability
MONITOR_PORT=8080
SERVICE_UNIT="web-app"
MAX_LOG_AGE="2d"

# 1. Maintain disk space by vacuuming journald logs
journalctl --vacuum-time=$MAX_LOG_AGE

# 2. Check if service is listening; restart if port is dead
if ! ss -tulpn | grep -q ":$MONITOR_PORT "; then
    echo "[$(date)] Alert: Port $MONITOR_PORT offline. Restarting $SERVICE_UNIT..."
    systemctl restart "$SERVICE_UNIT"
else
    echo "[$(date)] Health Check: $SERVICE_UNIT is active on $MONITOR_PORT."
fi
