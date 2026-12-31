#!/bin/bash
# VPS maintenance: monitor port 80 and vacuum logs
PORT=80
LOG_RETAIN="2d"

echo "[$(date)] Starting maintenance check..."

# 1. Clean journald logs older than retention period
journalctl --vacuum-time=$LOG_RETAIN

# 2. Check if specific port is listening
if ! ss -tuln | grep -q ":$PORT "; then
    echo "[ERROR] Port $PORT is down. Restarting service..."
    systemctl restart nginx || echo "Failed to restart nginx"
else
    echo "[SUCCESS] Port $PORT is active."
fi

echo "[$(date)] Maintenance complete."
