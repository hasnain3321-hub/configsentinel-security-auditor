import json
import html
from pathlib import Path

report = json.loads(
    Path("reports/policy-audit.json").read_text()
)

status = report["status"]
findings = report["findings"]

rows = ""

for finding in findings:
    rows += (
        "<tr>"
        f"<td>{html.escape(finding['control'])}</td>"
        f"<td>{html.escape(finding['severity'])}</td>"
        f"<td>{html.escape(finding['status'])}</td>"
        "</tr>"
    )

color = "#16a34a" if status == "PASS" else "#dc2626"

page = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>ConfigSentinel</title>
<style>
body {{
    background:#0f172a;
    color:white;
    font-family:Arial;
    padding:40px;
}}
.card {{
    background:#1e293b;
    padding:24px;
    border-radius:12px;
    margin:16px 0;
}}
table {{
    width:100%;
    border-collapse:collapse;
}}
td,th {{
    padding:12px;
    border-bottom:1px solid #475569;
    text-align:left;
}}
</style>
</head>
<body>
<h1>ConfigSentinel</h1>
<p>Automated Configuration Security Auditor</p>

<div class="card">
<h2 style="color:{color}">{status}</h2>
<p>Security findings: {len(findings)}</p>
</div>

<div class="card">
<h2>Security Controls</h2>
<table>
<tr><th>Control</th><th>Severity</th><th>Status</th></tr>
{rows}
</table>
</div>
</body>
</html>"""

Path("reports/configsentinel/dashboard.html").write_text(page)

print("Dashboard generated successfully")
