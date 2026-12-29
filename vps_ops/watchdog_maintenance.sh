#!/bin/bash
# VPS Health Watchdog: Monitors port and prunes logs
CHECK_PORT=8080
SERVICE_NAME="api-server"

# 1. Port Monitoring & Recovery
if ! ss -tulpn | grep -q ":$CHECK_PORT "; then
  echo "[$(date)] Port $CHECK_PORT down. Restarting $SERVICE_NAME..."
  systemctl restart "$SERVICE_NAME"
fi

# 2. Journald Maintenance (Keep last 24h to save VPS disk)
journalctl --vacuum-time=1d --quiet

# 3. Log Status
echo "Health check complete at $(date)"
