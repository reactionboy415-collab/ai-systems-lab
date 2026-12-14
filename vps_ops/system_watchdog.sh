#!/bin/bash
# VPS Maintenance: Cleanup journal and verify SSH availability
set -euo pipefail

echo "--- Cleaning journald logs (keeping last 3 days) ---"
journalctl --vacuum-time=3d

echo "--- Checking Port 22 (SSH) status ---"
if ! ss -tuln | grep -q ":22 "; then
  echo "[ALERT] Port 22 is not listening! Attempting sshd restart..."
  systemctl restart sshd
else
  echo "[OK] SSH service is healthy."
fi

echo "--- Maintenance complete ---"
