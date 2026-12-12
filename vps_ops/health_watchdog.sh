#!/bin/bash
# VPS Ops: Service Watchdog & Journald Cleanup
TARGET_PORT=443
TARGET_SVC="nginx"

# 1. Port Monitoring & Recovery
if ! ss -tuln | grep -q ":$TARGET_PORT "; then
  echo "Port $TARGET_PORT down. Attempting recovery..."
  systemctl restart "$TARGET_SVC"
  logger "vps_ops: Recovered $TARGET_SVC on port $TARGET_PORT"
fi

# 2. Journald Cleanup (Retention: 2 days)
journalctl --vacuum-time=2d

# 3. Status update
echo "Maintenance cycle complete."
logger "vps_ops: Health check and log maintenance cycle complete"
