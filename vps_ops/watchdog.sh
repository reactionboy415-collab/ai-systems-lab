#!/bin/bash
# Minimal watchdog for VPS service health and log management
PORT=8080
SERVICE_NAME="api-server"

# Check if port is active; if not, restart and prune logs
if ! ss -tulpn | grep -q ":$PORT "; then
    echo "[$(date)] Port $PORT inactive. Recovering $SERVICE_NAME..."
    systemctl restart "$SERVICE_NAME"
    
    # Maintenance: Keep last 2 days or 50MB of logs
    journalctl --vacuum-time=2d
    journalctl --vacuum-size=50M
fi

# Reset failed states to maintain clean telemetry
systemctl list-units --state=failed --no-legend | awk '{print $1}' | xargs -r systemctl reset-failed
