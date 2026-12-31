#!/bin/bash
# VPS Health Monitor: Watchdog + Log Management
TARGET_PORT=443
SERVICE_NAME="nginx"

# 1. Port Monitoring Watchdog
if ! ss -tln | grep -q ":$TARGET_PORT "; then
  echo "[$(date)] Port $TARGET_PORT down. Restarting $SERVICE_NAME..."
  systemctl restart "$SERVICE_NAME"
fi

# 2. Journald Log Cleanup (Retention: 2 days)
journalctl --vacuum-time=2d --quiet

# 3. Resource Snapshot
free -h >> /var/log/vps_usage.log
uptime >> /var/log/vps_usage.log
