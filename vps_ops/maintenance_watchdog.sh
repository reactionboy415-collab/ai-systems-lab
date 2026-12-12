#!/bin/bash
set -euo pipefail

# Vacuum journald logs older than 2 days to reclaim space
journalctl --vacuum-time=2d

# Map of critical ports to their respective systemd services
declare -A SERVICES=([80]="nginx" [443]="nginx" [3000]="api-server")

for port in "${!SERVICES[@]}"; do
  if ! ss -tulpn | grep -q ":$port "; then
    target="${SERVICES[$port]}"
    echo "[$(date)] Port $port offline. Restarting $target..."
    systemctl restart "$target"
  fi
done
