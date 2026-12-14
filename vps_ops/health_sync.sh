#!/bin/bash
# VPS Health Sync: Port monitoring & journal cleanup
MONITOR_PORT=80
LOG_RETENTION="200M"

# 1. Vacuum journald logs to free disk space
journalctl --vacuum-size="$LOG_RETENTION"

# 2. Check port status and notify systemd watchdog
if ss -tuln | grep -q ":$MONITOR_PORT "; then
    [[ -n "$NOTIFY_SOCKET" ]] && systemd-notify WATCHDOG=1
    echo "[$(date)] Port $MONITOR_PORT is active."
else
    echo "[$(date)] Critical: Port $MONITOR_PORT down. Restarting app..."
    systemctl restart generic-app.service
fi
