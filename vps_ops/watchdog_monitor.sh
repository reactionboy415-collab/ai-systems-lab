#!/bin/bash
SERVICE_NAME="nginx"
MONITOR_PORT=80
LOG_RETENTION="2d"

# Perform journald maintenance to prevent disk pressure
journalctl --vacuum-time="$LOG_RETENTION" --quiet

# Verify if service port is actively listening
if ! ss -tuln | grep -q ":$MONITOR_PORT "; then
  echo "[$(date)] Port $MONITOR_PORT down. Restarting $SERVICE_NAME..."
  systemctl restart "$SERVICE_NAME"
fi

# Exit with service status for systemd timer integration
systemctl is-active --quiet "$SERVICE_NAME" && exit 0 || exit 1
