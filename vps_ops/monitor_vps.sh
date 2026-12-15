#!/bin/bash
# Minimal VPS health script for systemd integration
CHECK_PORT=${1:-80}
UNIT_NAME="nginx"

# 1. Port Monitoring
ss -tuln | grep -q ":$CHECK_PORT " || {
    echo "$(date): Port $CHECK_PORT down. Restarting $UNIT_NAME."
    systemctl restart "$UNIT_NAME"
}

# 2. Journald Cleanup (Keep last 500M)
journalctl --vacuum-size=500M

# 3. Systemd Watchdog Support
[[ -n "$NOTIFY_SOCKET" ]] && systemd-notify WATCHDOG=1

echo "VPS Health check completed."
