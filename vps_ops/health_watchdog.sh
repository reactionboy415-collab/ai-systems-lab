#!/bin/bash
set -euo pipefail

TARGET_SVC="nginx"
LISTEN_PORT=80
LOG_LIMIT="200M"

echo "[$(date)] Maintenance started: vacuuming journals to ${LOG_LIMIT}"
journalctl --vacuum-size="${LOG_LIMIT}" >/dev/null 2>&1

echo "[$(date)] Monitoring health: port ${LISTEN_PORT}"
if ! ss -tulpn | grep -q ":${LISTEN_PORT} "; then
  echo "Service ${TARGET_SVC} down on port ${LISTEN_PORT}. Restarting..."
  systemctl restart "${TARGET_SVC}"
else
  echo "Service ${TARGET_SVC} is healthy."
fi
# End of health watchdog script
