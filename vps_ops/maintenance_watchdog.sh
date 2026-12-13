#!/bin/bash
# Minimal watchdog for service health and disk hygiene
CHECK_PORT=${1:-443}
DISK_LIMIT="500M"

# Port Monitoring
if ! ss -tuln | grep -q ":$CHECK_PORT "; then
  echo "ALERT: Port $CHECK_PORT unreachable" | systemd-cat -p err -t watchdog
else
  echo "Health: Port $CHECK_PORT active" | systemd-cat -p info -t watchdog
fi

# Journald Cleanup
CUR_SIZE=$(journalctl --disk-usage | awk '{print $NF}')
echo "Maintenance: Rotating logs (Current: $CUR_SIZE)"
journalctl --vacuum-size=$DISK_LIMIT --quiet
