#!/bin/bash
# Senior Architect VPS Maintenance Script
CHECK_PORT=443
SERVICE_UNIT="nginx"

# 1. Port Monitoring & Service Recovery
if ! ss -tuln | grep -q ":$CHECK_PORT "; then
    echo "[$(date)] Port $CHECK_PORT down. Restarting $SERVICE_UNIT..."
    systemctl restart "$SERVICE_UNIT"
fi

# 2. Journald Cleanup (Preserve 100MB max)
journalctl --vacuum-size=100M

# 3. Health Verification
if systemctl is-active --quiet "$SERVICE_UNIT"; then
    echo "Maintenance complete: $SERVICE_UNIT is healthy."
fi
