#!/bin/bash
# VPS maintenance: Journal cleanup and port watchdog
set -euo pipefail

PORT=8080
SERVICE="webapp"

echo "--- Maintenance log: $(date) ---"
# Purge systemd journal logs older than 2 days
journalctl --vacuum-time=2d

# Check if service port is active; restart if missing
if ! ss -tlnp | grep -q ":$PORT "; then
  echo "Alert: Port $PORT unreachable. Restarting $SERVICE..."
  systemctl restart "$SERVICE"
fi

echo "Maintenance cycle finished."
