#!/bin/bash
# VPS Maintenance: Log rotation and health check
set -euo pipefail

echo "--- Cleaning logs ---"
journalctl --vacuum-time=2d

PORT=8080
SERVICE="api-gateway"

if ! ss -tuln | grep -q ":$PORT "; then
  echo "Port $PORT down. Restarting $SERVICE..."
  systemctl restart "$SERVICE"
  logger "WATCHDOG: Restarted $SERVICE due to port $PORT failure"
else
  echo "Service $SERVICE is healthy on port $PORT"
fi
