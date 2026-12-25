#!/bin/bash
# VPS Health: Monitor port 8080 and prune journal logs > 500M
PORT=8080
MAX_LOG_SIZE="500M"

if ! ss -tuln | grep -q ":$PORT "; then
  echo "[$(date)] Port $PORT down. Restarting service..."
  systemctl restart my-app.service
fi

CURRENT_SIZE=$(journalctl --disk-usage | awk '{print $NF}')
echo "Current journal size: $CURRENT_SIZE. Vacuuming to $MAX_LOG_SIZE..."
journalctl --vacuum-size=$MAX_LOG_SIZE --quiet
