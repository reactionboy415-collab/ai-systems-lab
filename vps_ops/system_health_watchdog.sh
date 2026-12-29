#!/bin/bash
# Maintenance: Rotate journald logs to reclaim space
journalctl --vacuum-time=2d

# Configuration: Service and target port
TARGET_PORT=443
SERVICE_NAME="nginx"

# Monitor: Check if the specific port is listening
if ! ss -tunlp | grep -q ":$TARGET_PORT "; then
    echo "$(date): Port $TARGET_PORT is down. Attempting recovery..."
    systemctl restart "$SERVICE_NAME"
    
    # Verify recovery status
    sleep 2
    systemctl is-active --quiet "$SERVICE_NAME" || echo "Critical: Failed to restart $SERVICE_NAME"
fi
