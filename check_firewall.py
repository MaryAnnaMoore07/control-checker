import csv
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

command = "Get-NetFirewallProfile | Select-Object Name, Enabled | ConvertTo-Csv -NoTypeInformation"

result = subprocess.run(
    ["powershell", "-NoProfile", "-Command", command],
    capture_output=True,
    text=True,
)

if result.returncode != 0:
    print("Could not read firewall settings:", result.stderr)
    sys.exit(2)

findings = []
failed = 0
for row in csv.DictReader(result.stdout.splitlines()):
    if row["Enabled"] == "True":
        status = "pass"
        print("PASS:", row["Name"], "firewall is on")
    else:
        status = "fail"
        failed += 1
        print("FAIL:", row["Name"], "firewall is off")
    findings.append({"profile": row["Name"], "enabled": row["Enabled"], "status": status})

now = datetime.now(timezone.utc)
evidence = {
    "check": "Windows Firewall enabled on all profiles",
    "checked_at": now.isoformat(),
    "computer": platform.node(),
    "overall": "fail" if failed > 0 else "pass",
    "findings": findings,
}

Path("evidence").mkdir(exist_ok=True)
filename = Path("evidence") / f"firewall-{now:%Y%m%d-%H%M%S}.json"
filename.write_text(json.dumps(evidence, indent=2))
print("Evidence saved to", filename)

if failed > 0:
    sys.exit(1)