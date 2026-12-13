#!/bin/bash
PORT=8080
SERVICE="app_engine"
LOG="/var/log/vps_watchdog.log"
LIMIT="100M"

if ! ss -tuln | grep -q ":$PORT "; then
  echo "[$(date)] Port $PORT down. Restarting $SERVICE..." >> "$LOG"
  systemctl restart "$SERVICE"
fi

CUR_LOG=$(journalctl --disk-usage | awk '{print $NF}')
if [[ "$CUR_LOG" == *G* ]]; then
  journalctl --vacuum-size="$LIMIT"
  echo "[$(date)] Journald vacuumed to $LIMIT" >> "$LOG"
fi
