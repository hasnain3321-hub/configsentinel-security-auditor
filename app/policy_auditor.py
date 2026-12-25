import json
import sys
from pathlib import Path

def audit(config, policy):
    if not isinstance(config, dict):
        raise ValueError("Invalid configuration")

    if not isinstance(policy, dict) or not policy:
        raise ValueError("Invalid policy")

    findings = []

    for key, expected in policy.items():
        if type(expected) is not bool:
            raise ValueError(f"Invalid policy value: {key}")

        if config.get(key) is not expected:
            findings.append({
                "control": key,
                "severity": "HIGH",
                "status": "FAIL"
            })

    return findings

def main():
    try:
        config_path = (
            sys.argv[1] if len(sys.argv) > 1
            else "app/config.json"
        )

        config = json.loads(
            Path(config_path).read_text()
        )

        policy = json.loads(
            Path("policies/security-policy.json").read_text()
        )

        findings = audit(config, policy)

        report = {
            "status": "BLOCKED" if findings else "PASS",
            "findings": findings
        }

        Path("reports").mkdir(exist_ok=True)

        Path("reports/policy-audit.json").write_text(
            json.dumps(report, indent=2)
        )

        print(json.dumps(report, indent=2))
        return 1 if findings else 0

    except (OSError, ValueError) as exc:
        print(f"Audit error: {exc}")
        return 2

if __name__ == "__main__":
    sys.exit(main())
