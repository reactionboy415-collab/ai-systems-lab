#!/bin/bash
set -euo pipefail

# Configuration
PORT=8080
SERVICE_NAME="api-gateway"
MAX_LOG_SIZE="500M"

# 1. Port Watchdog: Restart service if listener is missing
if ! ss -tln | grep -q ":$PORT "; then
    echo "[$(date)] Port $PORT down. Restarting $SERVICE_NAME..."
    systemctl restart "$SERVICE_NAME"
fi

# 2. Log Maintenance: Prevent disk exhaustion
journalctl --vacuum-size="$MAX_LOG_SIZE"

# 3. System Health Check
systemctl is-system-running || echo "Warning: System status is $(systemctl is-system-running)"
