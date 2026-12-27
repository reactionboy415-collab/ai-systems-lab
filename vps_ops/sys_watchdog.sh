#!/bin/bash
# Minimal VPS maintenance and port monitor
TARGET_PORT=${1:-443}
LOG_AGE="7d"

echo "Starting system health check..."
# Cleanup journald logs to save disk space
journalctl --vacuum-time="$LOG_AGE"

# Check if service port is bound and active
if ss -tuln | grep -q ":$TARGET_PORT "; then
  echo "SUCCESS: Port $TARGET_PORT is listening."
  exit 0
else
  echo "CRITICAL: Port $TARGET_PORT is unreachable."
  systemctl list-units --state=failed --no-legend
  exit 1
fi
