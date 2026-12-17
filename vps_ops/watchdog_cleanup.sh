#!/bin/bash
TARGET_PORT=8080
SERVICE_NAME="myapp"

if ! ss -tuln | grep -q ":$TARGET_PORT "; then
  echo "[$(date)] Port $TARGET_PORT down. Cleaning logs and restarting..."
  # Maintain storage by limiting journal size before restart
  journalctl --vacuum-size=100M
  systemctl restart "$SERVICE_NAME"
  
  if [ $? -eq 0 ]; then
    echo "Successfully restored $SERVICE_NAME"
  else
    echo "Critical: Failed to restart $SERVICE_NAME" >&2
    exit 1
  fi
fi
