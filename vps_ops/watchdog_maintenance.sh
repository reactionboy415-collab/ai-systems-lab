#!/bin/bash
# Port watchdog and journald cleanup script
WATCH_PORT=8080
TARGET_SERVICE="web-app"
LOG_REDUCE_DAYS="7d"

# Perform journald maintenance
journalctl --vacuum-time=$LOG_REDUCE_DAYS

# Check port availability and restart service if necessary
if ! ss -tulpn | grep -q ":$WATCH_PORT "; then
  echo "[$(date)] CRITICAL: Port $WATCH_PORT unreachable. Restarting $TARGET_SERVICE..."
  systemctl restart "$TARGET_SERVICE"
else
  echo "[$(date)] OK: Health check successful for port $WATCH_PORT."
fi
