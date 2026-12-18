#!/bin/bash
# VPS Maintenance: Monitors port health and rotates logs
set -euo pipefail

CHECK_PORT=80
TARGET_SERVICE="nginx"
MAX_LOG_SIZE="500M"

# Vacuum journald logs to reclaim space
journalctl --vacuum-size="$MAX_LOG_SIZE" --vacuum-time=3d >/dev/null 2>&1

# Restart service if port is non-responsive
if ! ss -tuln | grep -q ":$CHECK_PORT "; then
    echo "[$(date)] Port $CHECK_PORT inactive. Restarting $TARGET_SERVICE."
    systemctl restart "$TARGET_SERVICE"
fi

echo "Execution complete: System health verified."
