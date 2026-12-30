#!/bin/bash
# VPS Health: Log cleanup and service watchdog
set -euo pipefail

echo "[$(date)] Running VPS maintenance..."
# 1. Clean up logs older than 2 days
journalctl --vacuum-time=2d

# 2. Check for active listeners on ports
CHECK_PORTS=(80 443)
for PORT in "${CHECK_PORTS[@]}"; do
  if ! ss -tuln | grep -q ":$PORT "; then
    echo "Port $PORT down. Restarting service..."
    systemctl restart nginx
  fi
done
echo "[$(date)] Maintenance complete."
