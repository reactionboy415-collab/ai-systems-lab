#!/bin/bash
# Minimal watchdog for service health and log maintenance
WATCH_PORT=8080
SERVICE_NAME="web-app"

# 1. Vacuum journal logs older than 3 days or exceeding 500M
echo "Starting journald cleanup..."
journalctl --vacuum-time=3d --vacuum-size=500M

# 2. Check if port is listening; restart service if down
if ! ss -tulpn | grep -q ":$WATCH_PORT "; then
    echo "[$(date)] ALERT: Port $WATCH_PORT down. Restarting $SERVICE_NAME."
    systemctl restart "$SERVICE_NAME"
    logger "watchdog: restarted $SERVICE_NAME due to port $WATCH_PORT failure"
else
    echo "[$(date)] SUCCESS: Port $WATCH_PORT is active."
fi
