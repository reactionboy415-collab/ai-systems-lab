#!/bin/bash
# VPS Health & Maintenance Script
set -euo pipefail

CHECK_PORT=${1:-80}
MAX_LOG_AGE="2d"

echo "[$(date)] Pruning journald logs..."
journalctl --vacuum-time="$MAX_LOG_AGE" --quiet

echo "[$(date)] Verifying port $CHECK_PORT..."
if ! ss -lnt | grep -q ":$CHECK_PORT "; then
    echo "Error: Port $CHECK_PORT is not listening." >&2
    exit 1
fi

echo "Health check passed."
