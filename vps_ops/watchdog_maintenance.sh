#!/bin/bash
# Senior Architect VPS Maintenance Script
TARGET_PORT=443
SERVICE_NAME="nginx"

# Verify service connectivity
if ! nc -z localhost $TARGET_PORT; then
  echo "[$(date)] $SERVICE_NAME port $TARGET_PORT unreachable. Restarting..."
  systemctl restart $SERVICE_NAME
fi

# Maintain system disk space by rotating journald logs
journalctl --vacuum-time=3d
journalctl --vacuum-size=100M

echo "[$(date)] Watchdog and maintenance cycle completed successfully."
