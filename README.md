# ConfigSentinel — Configuration Security Auditor

ConfigSentinel is an automated configuration security auditing project.
It checks application configurations against security policies and blocks insecure configurations.

## Features
- Policy-driven configuration auditing
- Secure and insecure configuration checks
- Automated security gate
- Python unit tests
- HTML security dashboard
- Jenkins CI pipeline with archived reports

## Technology Stack
Python, Bash, Jenkins, Git, JSON, HTML

## Run Locally

Run the unit tests:
    python3 -m unittest discover -s tests -v

Run the security verification:
    bash scripts/config-verify.sh

## Security Policy
The policy checks debug mode, TLS configuration, and authentication.

## Jenkins
The Jenkins pipeline is defined in Jenkinsfile.
It runs verification and archives generated reports.

## Project Status
Configuration security verification completed locally.
Docker image vulnerability findings are tracked separately and are not represented as zero-vulnerability results.
