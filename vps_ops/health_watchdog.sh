#!/bin/bash
# VPS Maintenance: Log vacuuming, port check, and systemd watchdog
set -euo pipefail

# 1. Cleanup journald logs older than 2 days
journalctl --vacuum-time=2d --quiet

# 2. Monitor critical ports (e.g., 22, 80, 443)
PORT_STATUS=$(ss -tulpn | grep -E ':22|:80|:443' || true)
if [[ -z "$PORT_STATUS" ]]; then
    echo "CRITICAL: No active listeners on standard ports" >&2
fi

# 3. Signal systemd watchdog if running as a service
if [[ -v NOTIFY_SOCKET ]]; then
    systemd-notify --ready --status="Logs rotated, ports monitored"
    systemd-notify WATCHDOG=1
fi
echo "Maintenance cycle completed: $(date)"
