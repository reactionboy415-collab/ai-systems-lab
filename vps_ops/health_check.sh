#!/bin/bash
set -euo pipefail

# Maintenance: Vacuum journald logs older than 2 days
echo "--- System Maintenance [$(date)] ---"
journalctl --vacuum-time=2d

# Watchdog: Verify critical service port (default: 443)
MONITOR_PORT=443
if ! ss -tln | grep -q ":$MONITOR_PORT "; then
  echo "[ALERT] Port $MONITOR_PORT unreachable. Restarting service..."
  systemctl restart nginx || echo "[FAIL] Service recovery failed."
else
  echo "[PASS] Port $MONITOR_PORT is actively listening."
fi

sync
exit 0
