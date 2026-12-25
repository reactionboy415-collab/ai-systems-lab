#!/bin/bash
CHECK_PORT=443
SERVICE_NAME="nginx"
MAX_LOG_SIZE="500M"

# Monitor port status and restart service if bound port is missing
if ! ss -tulpn | grep -q ":$CHECK_PORT "; then
  echo "[$(date)] Port $CHECK_PORT down. Restarting $SERVICE_NAME..."
  systemctl restart "$SERVICE_NAME"
fi

# Perform journald cleanup to maintain disk health
echo "Optimizing system logs..."
journalctl --vacuum-size="$MAX_LOG_SIZE" --quiet

echo "Health check completed."
