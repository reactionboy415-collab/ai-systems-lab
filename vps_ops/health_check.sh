#!/bin/bash
# VPS Health: Monitor port 8080 and rotate journals
PORT=8080
SERVICE="web_app"

# 1. Vacuum journald logs older than 2 days to prevent disk bloat
journalctl --vacuum-time=2d

# 2. Check if port is listening using socket statistics
if ! ss -tunlp | grep -q ":$PORT "; then
  echo "[$(date)] Port $PORT down. Restarting $SERVICE..."
  systemctl restart "$SERVICE"
else
  echo "[$(date)] Port $PORT is active."
fi
