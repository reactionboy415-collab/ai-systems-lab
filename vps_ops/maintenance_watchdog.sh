#!/bin/bash
PORT=8080; SVC="app-server"; MAX_LOG="500M"

# Health Check: Restart service if port is inactive
if ! ss -ltn | grep -q ":$PORT "; then
  echo "[$(date)] $SVC down on $PORT. Restarting..."
  systemctl restart "$SVC"
fi

# Storage Check: Vacuum journald logs if exceeding threshold
USAGE=$(journalctl --disk-usage | awk '{print $7}' | sed 's/[^0-9]//g')
if [ "${USAGE:-0}" -ge 500 ]; then
  echo "[$(date)] Vacuuming logs to $MAX_LOG..."
  journalctl --vacuum-size="$MAX_LOG"
fi
