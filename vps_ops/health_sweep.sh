#!/bin/bash
# VPS Health Watchdog and Journal Maintenance
TARGET_PORT=80
SERVICE_NAME="nginx"

# 1. Port Monitoring & Recovery
if ! ss -tuln | grep -q ":$TARGET_PORT "; then
    echo "[$(date)] Port $TARGET_PORT down. Restarting $SERVICE_NAME..."
    systemctl restart "$SERVICE_NAME"
fi

# 2. Log Rotation (Journald)
echo "Vacuuming journald logs to 100M..."
journalctl --vacuum-size=100M

# 3. Cleanup legacy temporary files
find /tmp -type f -atime +7 -delete
