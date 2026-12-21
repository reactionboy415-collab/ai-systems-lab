#!/bin/bash
set -euo pipefail
# 1. Vacuum journald logs older than 2 days to save disk
journalctl --vacuum-time=2d
# 2. Monitor critical ports (SSH, HTTP, HTTPS)
for port in 22 80 443; do
  ss -tln | grep -q ":$port " && echo "Port $port: OK" || echo "Port $port: DOWN"
done
# 3. Check for failed systemd services and exit accordingly
FAILED=$(systemctl list-units --state=failed --no-legend)
if [[ -z "$FAILED" ]]; then
  echo "Systemd: All units healthy"
else
  echo "Systemd Alerts: $FAILED"
  exit 1
fi
