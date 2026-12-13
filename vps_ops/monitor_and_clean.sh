#!/bin/bash
SERVICE="nginx"
PORT=80
MAX_AGE="3d"

# Port watchdog: check if service is listening
if ! ss -ltn | grep -q ":$PORT "; then
    echo "[$(date)] Port $PORT is down. Attempting restart of $SERVICE..."
    systemctl restart "$SERVICE"
fi

# Journald cleanup: prevent disk exhaustion
echo "[$(date)] Enforcing journal log retention: $MAX_AGE"
journalctl --vacuum-time="$MAX_AGE" --quiet

# Health check verification
systemctl is-active --quiet "$SERVICE" || exit 1
