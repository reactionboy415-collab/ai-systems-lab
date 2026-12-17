#!/bin/bash
# VPS Watchdog: Monitoring Port 8080 & Log Rotation
set -euo pipefail

TARGET_PORT=8080
RETENTION="3d"

# Check if port is listening, restart service if missing
if ! ss -tln | grep -q ":$TARGET_PORT "; then
  echo "Port $TARGET_PORT is down. Restarting app..."
  systemctl restart web-app.service
fi

# Maintain journald storage size and age
journalctl --vacuum-time="$RETENTION"
journalctl --vacuum-size=500M

echo "Maintenance complete: $(date)"
