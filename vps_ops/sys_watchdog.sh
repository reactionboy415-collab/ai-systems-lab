#!/bin/bash
set -euo pipefail

# Maintain: Keep logs under 500M or 7 days
journalctl --vacuum-size=500M --vacuum-time=7d

# Watchdog: Monitor port 80 (HTTP)
TARGET_PORT=80
if ! ss -tln | grep -q ":$TARGET_PORT "; then
  echo "[$(date)] Port $TARGET_PORT down, restarting service..." >&2
  systemctl restart nginx
  sleep 2
  ss -tln | grep -q ":$TARGET_PORT " || exit 1
fi

echo "System health check passed."
# Usage: Trigger via systemd.timer or cron every 5 minutes.
