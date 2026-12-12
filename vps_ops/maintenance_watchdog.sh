#!/bin/bash
# VPS Health Watchdog: Journal cleanup and Port monitoring
set -euo pipefail

# 1. Vacuum journald logs older than 2 days or exceeding 100M
journalctl --vacuum-time=2d --vacuum-size=100M

# 2. Monitor critical port (e.g., 80) and restart service if down
CHECK_PORT=80
SERVICE_NAME="nginx"

if ! ss -tuln | grep -q ":$CHECK_PORT "; then
    echo "$(date): Port $CHECK_PORT down. Restarting $SERVICE_NAME..."
    systemctl restart "$SERVICE_NAME"
fi

# 3. Report systemd failed units
FAILED_COUNT=$(systemctl --failed --quiet | grep -c "loaded") || true
[[ $FAILED_COUNT -gt 0 ]] && echo "Alert: $FAILED_COUNT failed systemd units."
