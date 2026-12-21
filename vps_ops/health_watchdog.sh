#!/bin/bash
# Senior Architect VPS Watchdog: Port Monitoring & Log Cleanup
CHECK_PORT=443
LOG_RETAIN="500M"

echo "[$(date)] Starting health check..."

# Port Monitor: Restart service if port is unresponsive
if ! ss -tuln | grep -q ":$CHECK_PORT "; then
    echo "Port $CHECK_PORT unavailable. Restarting web stack..."
    systemctl restart nginx
fi

# Disk Maintenance: Prune journald to prevent storage bloat
echo "Vacuuming systemd-journald to $LOG_RETAIN..."
journalctl --vacuum-size=$LOG_RETAIN

echo "[$(date)] Health check and maintenance completed."
