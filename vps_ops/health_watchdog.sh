#!/bin/bash
# Core VPS Maintenance Script
SERVICES=("nginx" "ssh")
PORT=443

# Cleanup old logs
journalctl --vacuum-time=3d

# Check port availability
if ! ss -ltn | grep -q ":$PORT "; then
  echo "[$(date)] Port $PORT unreachable. Recovering..."
  for svc in "${SERVICES[@]}"; do
    systemctl restart "$svc"
  done
fi

# Validate primary service state
systemctl is-active --quiet nginx || exit 1
