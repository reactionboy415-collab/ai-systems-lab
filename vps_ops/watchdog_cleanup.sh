#!/bin/bash
# VPS maintenance script for logs and service health
TARGET_PORT=8080
TARGET_SERVICE="backend"
LOG_RETENTION="500M"

echo "[$(date)] Running VPS maintenance tasks..."

# Clean systemd journal logs to free disk space
journalctl --vacuum-size=$LOG_RETENTION

# Check if port is listening and restart service if necessary
if ! ss -tulpn | grep -q ":$TARGET_PORT "; then
  echo "Port $TARGET_PORT down. Restarting $TARGET_SERVICE..."
  systemctl restart $TARGET_SERVICE
else
  echo "Service is healthy on port $TARGET_PORT"
fi
