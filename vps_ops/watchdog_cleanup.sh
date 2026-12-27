#!/bin/bash
# VPS Maintenance: Port Watchdog and Log Rotation
TARGET_PORT=8080
SERVICE_NAME="web-api"

echo "[$(date)] Running health checks..."
if ! ss -tulpn | grep -q ":$TARGET_PORT "; then
  echo "Port $TARGET_PORT down. Restarting $SERVICE_NAME..."
  systemctl restart "$SERVICE_NAME"
fi

echo "Performing journald cleanup..."
journalctl --vacuum-time=3d --quiet
journalctl --vacuum-size=100M --quiet

echo "System maintenance complete."
