#!/bin/bash
# VPS Maintenance: Journal cleanup and Port Watchdog
MAX_LOG_SIZE="100M"
CHECK_PORT=443
SERVICE="nginx"

echo "[$(date)] Starting maintenance..."

# Prevent disk saturation by vacuuming logs
journalctl --vacuum-size=$MAX_LOG_SIZE

# Verify if service port is active
if ! ss -tuln | grep -q ":$CHECK_PORT "; then
  echo "Alert: Port $CHECK_PORT is down. Restarting $SERVICE..."
  systemctl restart $SERVICE
else
  echo "Status: $SERVICE is responding on port $CHECK_PORT."
fi
