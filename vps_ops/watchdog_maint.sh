#!/bin/bash
# VPS Health Watchdog: Port monitoring and log rotation
WATCH_PORT=8080
SERVICE_NAME="api-server.service"
LOG_LIMIT="500M"

# 1. Port Monitoring: Restart service if port is not listening
if ! ss -tuln | grep -q ":$WATCH_PORT "; then
  echo "[$(date)] Port $WATCH_PORT down. Restarting $SERVICE_NAME..."
  systemctl restart "$SERVICE_NAME"
fi

# 2. Journald Cleanup: Vacuum logs to save disk space
echo "Vacuuming systemd journals to $LOG_LIMIT..."
journalctl --vacuum-size="$LOG_LIMIT"

# 3. System Status Summary
systemctl is-active "$SERVICE_NAME"
df -h / | awk 'NR==2 {print "Storage Usage: " $5}'
