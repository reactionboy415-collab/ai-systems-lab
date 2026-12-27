#!/bin/bash
# VPS health script: Log cleanup and watchdog
set -euo pipefail
SERVICES=("nginx" "sshd")
PORT=80

echo "--- Vacuuming logs ---"
journalctl --vacuum-time=2d

for svc in "${SERVICES[@]}"; do
  systemctl is-active --quiet "$svc" || systemctl restart "$svc"
done

if ! ss -tuln | grep -q ":$PORT "; then
  echo "Port $PORT offline"
  exit 1
fi
echo "System healthy"
