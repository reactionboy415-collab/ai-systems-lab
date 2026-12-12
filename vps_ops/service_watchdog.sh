#!/bin/bash
set -euo pipefail

PORT=${1:-8080}
SERVICE=${2:-nginx}

# Maintain journal logs to prevent disk exhaustion
journalctl --vacuum-size=100M --quiet

# Port monitoring logic for automated service recovery
if ! ss -tulpn | grep -q ":$PORT "; then
  echo "[$(date +'%T')] Port $PORT unreachable; restarting $SERVICE"
  systemctl restart "$SERVICE"
fi

# Support systemd watchdog protocol if integrated
[[ -n "${NOTIFY_SOCKET:-}" ]] && systemd-notify WATCHDOG=1
