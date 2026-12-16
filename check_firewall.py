import csv
import subprocess
import sys

command = "Get-NetFirewallProfile | Select-Object Name, Enabled | ConvertTo-Csv -NoTypeInformation"

result = subprocess.run(
    ["powershell", "-NoProfile", "-Command", command],
    capture_output=True,
    text=True,
)

if result.returncode != 0:
    print("Could not read firewall settings:", result.stderr)
    sys.exit(2)

failed = 0
for row in csv.DictReader(result.stdout.splitlines()):
    if row["Enabled"] == "True":
        print("PASS:", row["Name"], "firewall is on")
    else:
        failed += 1
        print("FAIL:", row["Name"], "firewall is off")

if failed > 0:
    sys.exit(1)