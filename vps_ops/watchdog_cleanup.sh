#!/bin/bash
# VPS maintenance: Journal cleanup + Port health check
PORT=8080
LOG_RETAIN="1d"

echo "--- Cleaning logs older than $LOG_RETAIN ---"
journalctl --vacuum-time=$LOG_RETAIN

echo "--- Checking Port $PORT ---"
if ! ss -tuln | grep -q ":$PORT "; then
  echo "Port $PORT is down. Restarting main-service..."
  systemctl restart main-service
else
  echo "Port $PORT is active."
  systemd-notify WATCHDOG=1
fi
