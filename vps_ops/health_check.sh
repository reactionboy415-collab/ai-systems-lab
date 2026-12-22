#!/bin/bash
# VPS Maintenance: Cleanup logs and verify services
set -euo pipefail

echo "--- Cleaning Journald logs > 2 days ---"
journalctl --vacuum-time=2d

echo "--- Checking critical ports ---"
for port in 80 443; do
    ss -tuln | grep -q ":$port " || echo "CRITICAL: Port $port unreachable"
done

echo "--- Systemd Watchdog ---"
systemctl list-units --state=failed --no-legend | while read -r unit _; do
    echo "Restarting failed unit: $unit"
    systemctl restart "$unit"
done
