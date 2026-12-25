#!/usr/bin/env bash
set -euo pipefail

echo "=== UNIT TESTS ==="

python3 -m unittest discover \
    -s tests \
    -p 'test_policy_auditor.py' -v

echo "=== NEGATIVE SECURITY TEST ==="

bash scripts/config-negative-test.sh

echo "=== POSITIVE SECURITY TEST ==="

bash scripts/config-security-gate.sh

cp reports/policy-audit.json \
    reports/configsentinel/positive-audit.json

echo "=== DASHBOARD GENERATION ==="

python3 scripts/config-dashboard.py

echo "=== ALL CHECKS PASSED ==="
