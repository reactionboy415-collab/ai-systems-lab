#!/bin/bash
# VPS Maintenance: Monitor port and prune system logs
CHECK_PORT=${1:-8080}
TARGET_SERVICE="web-app"

echo "[$(date)] Starting health check on port $CHECK_PORT..."
if ! ss -tulpn | grep -q ":$CHECK_PORT "; then
    echo "Port $CHECK_PORT inactive. Restarting $TARGET_SERVICE..."
    systemctl restart "$TARGET_SERVICE"
    logger -t vps-watchdog "Restarted $TARGET_SERVICE due to port failure."
fi

echo "Cleaning systemd journal (retaining 500M)..."
journalctl --vacuum-size=500M

echo "Current disk status:"
df -h / | awk 'NR==2 {print $5 " used on root partition"}'
