#!/bin/bash
# VPS Health Utility: Port monitor and journald maintenance
CHECK_PORT=443
MAX_LOG_SIZE="500M"

# Check if the target port is actively listening
if ! ss -tulpn | grep -q ":$CHECK_PORT "; then
  echo "ERROR: Port $CHECK_PORT is down." >&2
  exit 1
fi

# Maintain system disk health by pruning journal logs
journalctl --vacuum-size="$MAX_LOG_SIZE" --quiet

# Output status for systemd log visibility
echo "Health check passed: Port $CHECK_PORT active; logs vacuumed."
exit 0
