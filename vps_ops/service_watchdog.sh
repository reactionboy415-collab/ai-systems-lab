#!/bin/bash
# Minimal watchdog for VPS service health and log rotation
MONITOR_PORT=8080
TARGET_SERVICE="api-server"
DISK_THRESHOLD=85

# 1. Port Monitoring & Service Restart
if ! ss -tuln | grep -q ":$MONITOR_PORT "; then
  echo "[$(date)] Port $MONITOR_PORT down. Restarting $TARGET_SERVICE..."
  systemctl restart "$TARGET_SERVICE"
fi

# 2. Journald Cleanup on Disk Pressure
DISK_USAGE=$(df / --output=pcent | tail -1 | tr -dc '0-9')
if [ "$DISK_USAGE" -gt "$DISK_THRESHOLD" ]; then
  echo "[$(date)] Disk usage at ${DISK_USAGE}%. Vacuuming logs..."
  journalctl --vacuum-time=2d --vacuum-size=200M
fi
