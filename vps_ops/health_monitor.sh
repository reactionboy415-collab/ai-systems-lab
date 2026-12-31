#!/bin/bash
# Senior Systems Architect VPS Maintenance Script
MONITOR_PORT=${1:-8080}
LOG_LIMIT="500M"

# 1. Port Monitoring and Watchdog
if ! ss -tulpn | grep -q ":$MONITOR_PORT "; then
    echo "[$(date)] Port $MONITOR_PORT unreachable. Attempting recovery..."
    systemctl restart target-app.service
fi

# 2. Journald Maintenance
echo "Executing journald vacuum (Retention: $LOG_LIMIT)..."
journalctl --vacuum-size=$LOG_LIMIT

# 3. Resource Summary
uptime | awk '{print "Load Average: " $10 $11 $12}'
df -h / | awk 'NR==2 {print "Storage Usage: " $5}'
