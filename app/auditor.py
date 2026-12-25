import json
import sys
from pathlib import Path

def audit(config):
    findings = []

    checks = {
        "debug": False,
        "tls_enabled": True,
        "authentication": True
    }

    for key, expected in checks.items():
        if config.get(key) is not expected:
            findings.append({
                "control": key,
                "severity": "HIGH",
                "status": "FAIL"
            })

    return findings

def main():
    try:
        config = json.loads(
            Path("app/config.json").read_text()
        )

        findings = audit(config)

        Path("reports").mkdir(exist_ok=True)

        report = {
            "status": "BLOCKED" if findings else "PASS",
            "findings": findings
        }

        Path("reports/audit.json").write_text(
            json.dumps(report, indent=2)
        )

        print(json.dumps(report, indent=2))
        sys.exit(1 if findings else 0)

    except (OSError, ValueError, AttributeError) as exc:
        print(f"Audit error: {exc}")
        sys.exit(2)

if __name__ == "__main__":
    main()
