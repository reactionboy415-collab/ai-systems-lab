#!/bin/bash
# Minimalist VPS Watchdog for Systemd Integration
TARGET_PORT=${1:-80}
MAX_LOG_SIZE="500M"

# 1. Vacuum journald logs to prevent disk exhaustion
journalctl --vacuum-size="$MAX_LOG_SIZE"

# 2. Check if service port is active using socket statistics
if ! ss -tuln | grep -q ":$TARGET_PORT "; then
    echo "[ERROR] Port $TARGET_PORT unreachable at $(date)" >&2
    # Exit with failure to trigger systemd Restart=on-failure
    exit 1
fi

echo "[OK] Logs rotated and Port $TARGET_PORT is listening."
exit 0
