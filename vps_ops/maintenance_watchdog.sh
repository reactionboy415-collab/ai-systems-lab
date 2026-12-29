#!/bin/bash
# VPS maintenance: Cleanup logs and monitor critical ports
set -euo pipefail

echo "--- Housekeeping: journalctl ---"
journalctl --vacuum-size=100M

CHECK_PORT=80
SERVICE_NAME="nginx"

echo "--- Watchdog: Port $CHECK_PORT ---"
if ! ss -tuln | grep -q ":$CHECK_PORT "; then
  echo "[$(date)] Port $CHECK_PORT down. Restarting $SERVICE_NAME..."
  systemctl restart "$SERVICE_NAME"
else
  echo "[$(date)] Port $CHECK_PORT is active. System healthy."
fi
