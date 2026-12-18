#!/bin/bash
# VPS Maintenance: Rotates journald logs and monitors critical port status
set -euo pipefail

echo "[$(date)] Starting maintenance..."
journalctl --vacuum-time=2d

TARGET_PORT=80
SERVICE_NAME="nginx"

if ss -tuln | grep -q ":$TARGET_PORT "; then
  echo "OK: Port $TARGET_PORT is active."
else
  echo "ALERT: Port $TARGET_PORT is down. Attempting restart of $SERVICE_NAME..."
  systemctl restart "$SERVICE_NAME" || echo "ERROR: Failed to restart service."
fi
echo "[$(date)] Task completed."
