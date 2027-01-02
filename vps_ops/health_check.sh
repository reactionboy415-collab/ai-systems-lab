#!/bin/bash
# VPS Health Script: Port Monitoring & Log Cleanup
TARGET_PORT=8080
TARGET_SERVICE="app-service"

# 1. Port Monitoring: Restart service if port is inactive
if ! ss -tuln | grep -q ":$TARGET_PORT "; then
    echo "[$(date)] Port $TARGET_PORT down. Restarting $TARGET_SERVICE..."
    systemctl restart "$TARGET_SERVICE"
fi

# 2. Storage Maintenance: Clear journald logs older than 2 days
journalctl --vacuum-time=2d

# 3. Notify systemd watchdog if running as a service
if [ "$NOTIFY_SOCKET" ]; then
    systemd-notify WATCHDOG=1
fi

logger "VPS health check: Port $TARGET_PORT verified, logs vacuumed."
