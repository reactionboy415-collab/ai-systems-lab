#!/bin/bash
# VPS Maintenance: Journal cleanup and Port Health
set -euo pipefail

PORT=${1:-80}
SERVICE="nginx"

echo "[$(date)] Starting maintenance..."
# Vacuum logs older than 3 days
journalctl --vacuum-time=3d

# Health check: Restart service if port is not listening
if ! ss -tuln | grep -q ":$PORT "; then
    echo "Alert: Port $PORT down. Restarting $SERVICE..."
    systemctl restart "$SERVICE"
else
    echo "Success: Port $PORT is active."
fi
