import csv
import subprocess
import sys
import json
import platform
from datetime import datetime, timezone
from pathlib import Path

command = (
    "Get-CimInstance -Namespace root/SecurityCenter2 -ClassName AntiVirusProduct "
    "| Select-Object displayName, productState | ConvertTo-Csv -NoTypeInformation"
)

result = subprocess.run(
    ["powershell", "-NoProfile", "-Command", command],
    capture_output=True,
    text=True,
)

if result.returncode != 0:
    print("Could not read antivirus status:", result.stderr)
    sys.exit(2)

protected = False
findings = []

for row in csv.DictReader(result.stdout.splitlines()):
    state = int(row["productState"])
    is_on = (state & 0x1000) != 0
    print(row["displayName"], "PROTECTING" if is_on else "NOT PROTECTING")

    if is_on:
        protected = True
        
    findings.append({"product": row["displayName"], "product_state": state, "on": is_on})

now = datetime.now(timezone.utc)
evidence = {
    "check": "At least one antivirus product is on",
    "checked_at": now.isoformat(),
    "computer": platform.node(),
    "overall": "pass" if protected else "fail",
    "findings": findings,
}

Path("evidence").mkdir(exist_ok=True)
filename = Path("evidence") / f"antivirus-{now:%Y%m%d-%H%M%S}.json"
filename.write_text(json.dumps(evidence, indent=2))
print("Evidence saved to", filename)

if protected:
    print("PASS: at least one antivirus product is on")
else:
    print("FAIL: no antivirus product is on")
    sys.exit(1)