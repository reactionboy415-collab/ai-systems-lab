#!/bin/bash
# VPS Health: Monitors port 443 and clears old journal logs
PORT=443
SERVICE="nginx"

# Keep journald size in check (last 2 days only)
journalctl --vacuum-time=2d > /dev/null 2>&1

# Verify port is listening and notify systemd
if ss -tuln | grep -q ":$PORT "; then
  systemd-notify WATCHDOG=1
  echo "Service $SERVICE is healthy on $PORT"
else
  echo "Service $SERVICE port $PORT not found, restarting..."
  systemctl restart "$SERVICE"
fi
