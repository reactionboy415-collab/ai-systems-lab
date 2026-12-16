#!/bin/bash
# Minimalist VPS watchdog and maintenance
CHECK_PORT=80
TARGET_SVC="nginx"

echo "--- VPS Health Check: $(date) ---"

# Clean logs older than 2 days to prevent disk bloat
journalctl --vacuum-time=2d --quiet

# Check if port is active; if not, attempt service restart
if ! ss -tulpn | grep -q ":${CHECK_PORT} "; then
  echo "Port ${CHECK_PORT} unreachable. Restarting ${TARGET_SVC}..."
  systemctl restart "${TARGET_SVC}"
else
  echo "Service ${TARGET_SVC} on port ${CHECK_PORT} is healthy."
fi

# Note: Add to crontab: */5 * * * * /path/to/watchdog.sh
