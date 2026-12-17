#!/bin/bash
set -euo pipefail

# Cleanup journald logs to 100M
journalctl --vacuum-size=100M

# Monitor port 80 and restart service if missing
CHECK_PORT=80
if ss -tuln | grep -q ":$CHECK_PORT "; then
    echo "Port $CHECK_PORT status: OK"
else
    echo "Port $CHECK_PORT status: DOWN. Triggering restart..."
    systemctl restart nginx || echo "Failed to restart nginx"
fi

echo "VPS maintenance tasks completed at $(date)"
