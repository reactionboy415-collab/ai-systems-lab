#!/bin/bash
# VPS Ops: Journal cleanup and Port Watchdog
PORT=8080
SERVICE="web-app"

echo "[$(date)] Starting maintenance..."

# Vacuum journal logs older than 3 days
journalctl --vacuum-time=3d

# Check if port is listening via socket statistics
if ! ss -tulpn | grep -q ":$PORT "; then
  echo "Port $PORT not found. Restarting $SERVICE..."
  systemctl restart "$SERVICE"
else
  echo "Service $SERVICE is healthy."
fi

echo "Maintenance task completed."
