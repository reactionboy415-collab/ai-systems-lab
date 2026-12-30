#!/bin/bash
# Standard VPS maintenance and watchdog script
set -euo pipefail

PORT=8080
VACUUM_TIME="2d"

# 1. Optimize disk space by pruning system logs
journalctl --vacuum-time="${VACUUM_TIME}" >/dev/null 2>&1

# 2. Verify critical service availability via port check
if ! ss -tulpn | grep -q ":${PORT} "; then
    echo "Error: Service on port ${PORT} is unreachable." >&2
    exit 1
fi

# 3. Notify systemd that service is healthy
systemd-notify WATCHDOG=1
echo "Maintenance and health check completed at $(date)"
