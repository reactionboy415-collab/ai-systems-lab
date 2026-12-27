#!/bin/bash
# Senior Architect VPS Watchdog: Port monitoring & Journald maintenance
CHECK_PORT=8080
SVC_UNIT="api-server"
DISK_RESERVE="500M"

monitor_and_clean() {
  if ! ss -tuln | grep -q ":$CHECK_PORT "; then
    echo "[$(date)] CRITICAL: Port $CHECK_PORT down. Cycling $SVC_UNIT..."
    systemctl restart "$SVC_UNIT"
    journalctl --vacuum-size="$DISK_RESERVE"
    logger "watchdog: restarted $SVC_UNIT and cleaned journald"
  else
    echo "[$(date)] INFO: Service $SVC_UNIT is healthy."
  fi
}

monitor_and_clean
