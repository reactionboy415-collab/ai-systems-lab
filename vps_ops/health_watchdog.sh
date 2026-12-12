#!/bin/bash
PORT=${1:-8080}
SERVICE="api-service"
# Clean logs older than 2 days to save disk space
journalctl --vacuum-time=2d
# Check if port is listening; restart if missing
if ! ss -tulpn | grep -q ":$PORT "; then
  echo "[$(date)] Port $PORT down; restarting $SERVICE"
  systemctl restart "$SERVICE"
  sleep 3
fi
# Verify active status and exit
if systemctl is-active --quiet "$SERVICE"; then
  echo "$SERVICE is running healthy."
else
  echo "Critical: $SERVICE recovery failed."
  exit 1
fi
