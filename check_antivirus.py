import csv
import subprocess
import sys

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

for row in csv.DictReader(result.stdout.splitlines()):
    state = int(row["productState"])
    is_on = (state & 0x1000) != 0
    print(row["displayName"], "PROTECTING" if is_on else "NOT PROTECTING")

    if is_on:
        protected = True

if protected:
    print("PASS: at least one antivirus product is on")
else:
    print("FAIL: no antivirus product is on")
    sys.exit(1)