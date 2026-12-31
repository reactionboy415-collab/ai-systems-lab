#!/bin/bash
# VPS Maintenance: Journal cleanup and Port Watchdog
set -euo pipefail

echo "--- Starting VPS Health Check ---"
# Cleanup logs older than 2 days to prevent disk pressure
journalctl --vacuum-time=2d

# Monitor critical service port (e.g., Web Server)
TARGET_PORT=80
SERVICE_NAME="nginx"

if ! ss -tulpn | grep -q ":$TARGET_PORT "; then
    echo "CRITICAL: Port $TARGET_PORT is down. Attempting recovery..."
    systemctl restart "$SERVICE_NAME"
else
    echo "OK: Port $TARGET_PORT is active."
fi

echo "--- Maintenance Complete ---"
