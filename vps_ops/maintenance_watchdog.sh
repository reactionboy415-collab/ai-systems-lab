#!/bin/bash
# Core VPS maintenance script for port monitoring and log hygiene
CHECK_PORT=443
MAX_LOG_SIZE="300M"

# 1. Verify service availability via network port
if ! ss -tuln | grep -q ":$CHECK_PORT "; then
  echo "[$(date)] Port $CHECK_PORT not found. Restarting service..."
  systemctl restart nginx
fi

# 2. Prevent journald from consuming excessive disk space
echo "Vacuuming system logs older than 7 days..."
journalctl --vacuum-time=7d
journalctl --vacuum-size=$MAX_LOG_SIZE

echo "VPS maintenance task completed."
