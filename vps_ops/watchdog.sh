#!/bin/bash
# Monitor app port and rotate logs to save VPS space
APP_PORT=8080
APP_SVC="webapp.service"

if ! ss -tuln | grep -q ":$APP_PORT "; then
  echo "Port $APP_PORT down. Restarting $APP_SVC..."
  systemctl restart "$APP_SVC"
fi

# Vacuum journald logs older than 2 days
journalctl --vacuum-time=2d

# Check systemd failed units
FAILED=$(systemctl list-units --state=failed --no-legend | wc -l)
[ "$FAILED" -gt 0 ] && echo "Warning: $FAILED failed units detected."
