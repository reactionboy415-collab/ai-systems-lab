#!/bin/bash
# VPS Maintenance: Watchdog and Log Management
PORT=${1:-80}
MAX_LOG_SIZE="100M"

echo "[$(date)] Initiating health check on port $PORT..."

if ! ss -tuln | grep -q ":$PORT "; then
    echo "Alert: Port $PORT unreachable. Restarting services..."
    systemctl restart nginx || echo "Service recovery failed."
fi

# Prevent disk exhaustion by clearing old logs
journalctl --vacuum-size=$MAX_LOG_SIZE --quiet

echo "Maintenance cycle finished."
