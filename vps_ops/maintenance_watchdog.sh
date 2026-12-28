#!/bin/bash
# Minimal VPS maintenance script
set -euo pipefail

# Keep journal logs under 500M
journalctl --vacuum-size=500M

# Check if critical service is listening
TARGET_PORT=443
if ! ss -tuln | grep -q ":$TARGET_PORT "; then
    echo "Warning: Port $TARGET_PORT is not active." >&2
    # systemctl restart nginx
fi

# Signal systemd watchdog if active
if [ -n "${WATCHDOG_USEC:-}" ]; then
    systemd-notify WATCHDOG=1
fi
echo "Maintenance check completed: $(date)"
