#!/usr/bin/env bash
set -euo pipefail

echo "=== ConfigSentinel Security Gate ==="

python3 app/policy_auditor.py "${1:-app/config.json}"

echo "SECURITY GATE: PASSED"
