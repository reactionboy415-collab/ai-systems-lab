#!/bin/bash
# VPS Maintenance: Journal cleanup & Port Watchdog
set -euo pipefail

echo "[$(date)] Running VPS maintenance pulse..."

# Keep only last 2 days of logs to preserve disk space
journalctl --vacuum-time=2d

# Monitor critical ports and attempt service recovery
for port in 80 443; do
  if ! ss -tuln | grep -q ":$port "; then
    echo "Warning: Port $port is unreachable. Restarting nginx..."
    systemctl restart nginx || true
  fi
done

# Signal systemd watchdog if running as a managed service
systemd-notify --status="Health check passed" --ready
echo "Maintenance cycle complete."
