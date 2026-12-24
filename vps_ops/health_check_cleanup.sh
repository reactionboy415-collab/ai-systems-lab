#!/bin/bash
# VPS Health Watchdog: Port Monitoring & Journal Cleanup
PORT=8080
SERVICE_NAME="api-gateway"
LOG_RETAIN_SIZE="500M"

echo "[$(date)] Checking port $PORT..."
if ! ss -tuln | grep -q ":$PORT "; then
  echo "Service $SERVICE_NAME down. Restarting..."
  systemctl restart "$SERVICE_NAME"
fi

echo "Performing journald maintenance..."
journalctl --vacuum-time=3d
journalctl --vacuum-size="$LOG_RETAIN_SIZE"

echo "System maintenance complete."
