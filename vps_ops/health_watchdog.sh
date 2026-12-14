#!/bin/bash
# VPS Maintenance: Watchdog for port 8080 and log pruning
PORT=8080
RETENTION="2d"
MAX_DISK="500M"

# 1. Port Monitoring: Verify service listener state
if ! ss -Htlm "sport == :$PORT" | grep -q "LISTEN"; then
    logger -t vps-ops "Port $PORT down. Triggering service restart."
    systemctl restart app.service
fi

# 2. Journald Maintenance: Vacuum logs by time and volume
journalctl --vacuum-time=$RETENTION
journalctl --vacuum-size=$MAX_DISK

echo "[$(date)] VPS health check and cleanup completed."
