#!/bin/bash
# VPS Health Script: Monitor essential ports and rotate logs
CHECK_PORT=80
LOG_LIMIT="500M"

echo "[$(date)] Initiating system maintenance..."

# 1. Prevent disk exhaustion by vacuuming journald logs
journalctl --vacuum-size=$LOG_LIMIT

# 2. Port monitoring: verify service is listening
if ! ss -tuln | grep -q ":$CHECK_PORT "; then
    echo "Warning: Port $CHECK_PORT is unreachable. Restarting service..."
    systemctl restart nginx || echo "Critical: Failed to restart Nginx."
else
    echo "Success: Port $CHECK_PORT is active."
fi

echo "Maintenance cycle completed successfully."
