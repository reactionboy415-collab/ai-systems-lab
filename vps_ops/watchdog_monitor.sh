#!/bin/bash
TARGET_PORT=8080
JOURNAL_LIMIT="200M"

# Port Health Check
if ! ss -tulpn | grep -q ":$TARGET_PORT "; then
    systemctl restart application.service
    echo "Service recovery initiated for port $TARGET_PORT"
fi

# Storage Maintenance
LOG_PERCENT=$(df /var/log --output=pcent | tail -1 | tr -dc '0-9')
if [ "$LOG_PERCENT" -ge 90 ]; then
    journalctl --vacuum-size=$JOURNAL_LIMIT
fi

# Systemd Watchdog Pulse
systemd-notify WATCHDOG=1
