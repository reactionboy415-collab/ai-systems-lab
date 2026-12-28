#!/bin/bash
# VPS Health Monitor: Port checking and Log vacuuming
CHECK_PORT=443
TARGET_SERVICE="nginx"

# Restart service if port is not listening
if ! ss -tulpn | grep -q ":$CHECK_PORT "; then
    echo "[$(date)] Port $CHECK_PORT down. Restarting $TARGET_SERVICE."
    systemctl restart "$TARGET_SERVICE"
fi

# Prune journald logs to save disk space
echo "Vacuuming logs..."
journalctl --vacuum-time=3d
journalctl --vacuum-size=200M

echo "Status: OK"
