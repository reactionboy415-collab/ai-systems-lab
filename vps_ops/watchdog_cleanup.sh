#!/bin/bash
SERVICE="nginx"
PORT=80
MAX_LOG_SIZE="100M"

# 1. Clean up logs to prevent disk pressure
journalctl --vacuum-size=$MAX_LOG_SIZE --quiet

# 2. Port monitoring & Systemd watchdog logic
if ! ss -tulpn | grep -q ":$PORT "; then
    echo "$(date): Port $PORT down. Restarting $SERVICE..."
    systemctl restart $SERVICE
else
    # Clear any failed states if service is healthy
    systemctl reset-failed $SERVICE
fi
