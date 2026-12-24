#!/bin/bash
# VPS Maintenance: Port monitoring and log cleanup
PORT=8080
SERVICE="backend"

# Monitor service by port and restart if down
if ! ss -ltn | grep -q ":$PORT "; then
  echo "[$(date)] Port $PORT inactive. Restarting $SERVICE..."
  systemctl restart "$SERVICE"
fi

# Manage log growth by vacuuming old entries
echo "Cleaning up system logs..."
journalctl --vacuum-time=2d

# Output current health status
uptime -p
systemctl is-active "$SERVICE"
df -h / | awk 'NR==2 {print "Disk Usage: " $5}'
