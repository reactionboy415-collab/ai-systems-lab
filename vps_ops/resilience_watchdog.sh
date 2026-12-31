#!/bin/bash
# VPS Maintenance & Service Watchdog
TARGET_PORT=8080
SERVICE_NAME="app-server"

# 1. Vacuum journald logs older than 2 days
journalctl --vacuum-time=2d

# 2. Monitor port and restart service if down
if ! ss -tuln | grep -q ":$TARGET_PORT "; then
    echo "[$(date)] Port $TARGET_PORT down. Restarting $SERVICE_NAME..."
    systemctl restart "$SERVICE_NAME"
    # Trigger systemd watchdog if configured
    systemd-notify WATCHDOG=1 2>/dev/null
else
    echo "[$(date)] Service on $TARGET_PORT is healthy."
fi
