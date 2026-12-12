#!/bin/bash
# VPS Health: Journal cleanup and port watchdog
set -euo pipefail

MAX_LOG_AGE="2d"
TARGET_PORT=443
SERVICE_NAME="nginx"

echo "[$(date)] Starting maintenance..."
# 1. Vacuum journald logs to reclaim disk space
journalctl --vacuum-time="${MAX_LOG_AGE}"

# 2. Monitor port and restart service if inactive
if ! ss -tulpn | grep -q ":${TARGET_PORT} "; then
    echo "Alert: Port ${TARGET_PORT} down. Restarting ${SERVICE_NAME}..."
    systemctl restart "${SERVICE_NAME}"
else
    echo "Status: Service ${SERVICE_NAME} is healthy."
fi
