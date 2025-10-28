#!/usr/bin/env bash
set -euo pipefail
OUT="logs"
mkdir -p "$OUT"
dmesg > "$OUT/dmesg.txt" || true
journalctl -xe > "$OUT/journalctl.txt" || true
vmstat 1 5 > "$OUT/vmstat.txt" || true
iostat -xz 1 5 > "$OUT/iostat.txt" || true
smartctl -a /dev/sda > "$OUT/smartctl_sda.txt" || true
ipmitool sensor > "$OUT/ipmi_sensors.txt" || true
echo "[OK] Logs written to $OUT"
