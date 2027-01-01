#!/bin/bash
# VPS Maintenance: Log cleanup and service port watchdog
set -euo pipefail

LOG_RETAIN_DAYS="2d"
MONITOR_PORT=443

echo "[$(date)] Starting maintenance..."

echo "Cleaning journald logs older than $LOG_RETAIN_DAYS..."
journalctl --vacuum-time="$LOG_RETAIN_DAYS"

echo "Checking status of port $MONITOR_PORT..."
if ! ss -tulpn | grep -q ":$MONITOR_PORT "; then
  echo "CRITICAL: Port $MONITOR_PORT is down!"
  # systemctl restart nginx
else
  echo "OK: Port $MONITOR_PORT is reachable."
fi

free -h | awk '/^Mem:/ {print "RAM Usage: " $3 "/" $2}'
