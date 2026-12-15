#!/bin/bash
# VPS Health: Monitors port 8080 and cleans system logs
PORT=8080
SERVICE="backend-api"

# Check if service port is active; restart if missing
if ! ss -tulpn | grep -q ":$PORT "; then
  echo "[$(date)] Port $PORT down. Restarting $SERVICE..."
  systemctl restart "$SERVICE"
fi

# Maintain storage by vacuuming logs older than 3 days
journalctl --vacuum-time=3d

# Clear failed states to ensure clean systemd status
systemctl reset-failed "$SERVICE"

echo "[$(date)] Watchdog cycle complete."
