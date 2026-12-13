#!/bin/bash
# VPS Maintenance: Rotate journald logs and monitor critical ports

# 1. Vacuum journald logs older than 3 days to save disk space
journalctl --vacuum-time=3d

# 2. Port Watchdog: Ensure service is listening on port 443
PORT=443
SERVICE_NAME="nginx"

if ! ss -tulpn | grep -q ":$PORT "; then
    echo "[$(date)] Port $PORT is down. Attempting to restart $SERVICE_NAME..."
    systemctl restart "$SERVICE_NAME"
fi

# 3. Check for high memory usage (alert if > 90%)
free | awk '/Mem/{if($3/$2 > 0.9) print "WARNING: High memory usage detected"}'
