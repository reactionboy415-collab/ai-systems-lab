#!/bin/bash
# VPS Health: Monitor critical port and rotate journald logs
SERVICE_UNIT="nginx"
CHECK_PORT=80
RETENTION="2d"

echo "[$(date)] Initializing system maintenance..."
journalctl --vacuum-time=$RETENTION

if ! ss -tuln | grep -q ":$CHECK_PORT "; then
    echo "Alert: Port $CHECK_PORT is down. Restarting $SERVICE_UNIT..."
    systemctl restart $SERVICE_UNIT
    logger "Watchdog restarted $SERVICE_UNIT due to port $CHECK_PORT timeout"
else
    echo "Status: $SERVICE_UNIT is healthy on port $CHECK_PORT."
fi
