#!/bin/bash
# VPS Health: Journal cleanup and service watchdog
LOG_LIMIT="200M"
CHECK_PORT=443
SERVICE_NAME="nginx"

echo "[$(date)] Starting VPS maintenance..."

# 1. Vacuum journald logs to free disk space
journalctl --vacuum-size=$LOG_LIMIT

# 2. Check if critical port is listening
if ! ss -tulpn | grep -q ":$CHECK_PORT "; then
  echo "Port $CHECK_PORT not responding. Restarting $SERVICE_NAME..."
  systemctl restart $SERVICE_NAME
fi

# 3. Verify systemd unit state
systemctl is-active --quiet $SERVICE_NAME || systemctl restart $SERVICE_NAME
echo "Maintenance complete."
