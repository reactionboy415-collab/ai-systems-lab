#!/bin/bash
# VPS Maintenance: Monitor port 8080 and manage journald logs
PORT=8080
SERVICE="web-app"
THRESHOLD=85

# Cleanup logs if disk usage is high
USAGE=$(df / | awk 'NR==2 {print $5}' | tr -d '%')
if [ "$USAGE" -gt "$THRESHOLD" ]; then
    journalctl --vacuum-size=50M
fi

# Restart service if port is unreachable
if ! ss -tulpn | grep -q ":$PORT "; then
    systemctl restart "$SERVICE"
    logger "Watchdog: $SERVICE restarted due to port $PORT failure"
fi
