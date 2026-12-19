#!/bin/bash
PORT=80
SERVICE_NAME="nginx"
RETENTION_DAYS="3d"

# Port Monitoring: Restart service if TCP check fails
if ! nc -z localhost $PORT; then
  echo "[$(date)] Port $PORT down, restarting $SERVICE_NAME..."
  systemctl restart $SERVICE_NAME
fi

# Journald Cleanup: Prune logs older than retention period
echo "[$(date)] Vacuuming logs older than $RETENTION_DAYS..."
journalctl --vacuum-time="$RETENTION_DAYS" --quiet

# Final Status Verification
CURRENT_STATE=$(systemctl is-active "$SERVICE_NAME")
echo "Health Check Complete: $SERVICE_NAME is $CURRENT_STATE."
