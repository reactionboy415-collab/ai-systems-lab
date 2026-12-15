#!/bin/bash
# VPS Health Watchdog: Cleanup logs and monitor critical ports/services
SERVICES=("ssh" "nginx" "docker")
CHECK_PORT=80

echo "[$(date)] Starting maintenance check..."
journalctl --vacuum-time=2d --vacuum-size=100M

for svc in "${SERVICES[@]}"; do
    systemctl is-active --quiet "$svc" || (echo "Restarting $svc..." && systemctl restart "$svc")
done

if ! ss -tuln | grep -q ":$CHECK_PORT "; then
    echo "Warning: Port $CHECK_PORT unreachable. Reloading web server..."
    systemctl reload nginx
fi
echo "[$(date)] System health check completed."
