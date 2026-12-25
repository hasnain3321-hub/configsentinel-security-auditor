#!/usr/bin/env bash
set -euo pipefail

echo "=== Negative Security Test ==="

set +e
python3 app/policy_auditor.py \
    tests/fixtures/insecure-config.json
RESULT=$?
set -e

if [ "$RESULT" -eq 1 ]; then
    echo "PASS: Insecure configuration blocked"
else
    echo "FAIL: Unexpected exit code $RESULT"
    exit 1
fi

cp reports/policy-audit.json \
    reports/configsentinel/negative-audit.json
