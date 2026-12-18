#!/bin/bash
# Lightweight VPS health and maintenance script
CHECK_PORT=${1:-80}
MAX_LOG_SIZE="500M"

echo "[$(date)] Starting health check on port $CHECK_PORT..."
if ! ss -lnt | grep -q ":$CHECK_PORT "; then
  echo "Service on $CHECK_PORT is down. Attempting restart..."
  systemctl restart nginx || echo "Restart failed."
fi

echo "Vacuuming journald logs to $MAX_LOG_SIZE..."
journalctl --vacuum-size=$MAX_LOG_SIZE

echo "--- System Status ---"
uptime -p
df -h / | awk 'NR==2 {print "Disk Usage: " $5}'
free -h | awk '/^Mem:/ {print "Memory: " $3 "/" $2}'
