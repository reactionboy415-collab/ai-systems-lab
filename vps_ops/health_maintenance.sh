#!/bin/bash
# Senior Architect VPS Maintenance Script
PORT=443
SERVICE="nginx"

# 1. Port Monitoring: Restart service if port is down
if ! ss -tulpn | grep -q ":$PORT "; then
  logger -t watchdog "Port $PORT down. Restarting $SERVICE..."
  systemctl restart "$SERVICE"
fi

# 2. Journald Cleanup: Keep logs under 500M or 3 days
journalctl --vacuum-time=3d
journalctl --vacuum-size=500M

# 3. Status Verification
systemctl is-active --quiet "$SERVICE" || echo "Critical: $SERVICE recovery failed."
