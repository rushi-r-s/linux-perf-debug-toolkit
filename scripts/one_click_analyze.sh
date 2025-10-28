#!/usr/bin/env bash
set -euo pipefail
./scripts/collect_metrics.sh
mkdir -p reports
python3 analyzers/analyze_logs.py | tee reports/summary.txt
