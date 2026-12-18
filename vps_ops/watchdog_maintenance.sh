#!/bin/bash
# Core VPS maintenance script for monitoring and log rotation
PORT=443
SERVICE="nginx"

# Check if service port is listening
if ! ss -tuln | grep -q ":$PORT "; then
    echo "[$(date)] Port $PORT offline. Restarting $SERVICE..."
    systemctl restart "$SERVICE"
fi

# Clean up journald logs to free disk space
echo "Cleaning up systemd logs..."
journalctl --vacuum-time=2d

# Verification log
logger "VPS watchdog: checked $SERVICE on port $PORT."
