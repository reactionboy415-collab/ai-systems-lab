#!/bin/bash
# Monitor critical port and rotate logs if service failure detected
CHECK_PORT=8080
SERVICE_NAME="web-app"
LOG_RETENTION="2d"

if ! ss -tuln | grep -q ":$CHECK_PORT "; then
    echo "[$(date)] Port $CHECK_PORT inactive. Cleaning logs..."
    journalctl --vacuum-time=$LOG_RETENTION

    echo "[$(date)] Restarting service $SERVICE_NAME..."
    systemctl restart "$SERVICE_NAME"

    if systemctl is-active --quiet "$SERVICE_NAME"; then
        logger "vps_ops: Successfully recovered $SERVICE_NAME on port $CHECK_PORT"
    fi
fi
