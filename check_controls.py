import csv
import sys

if len(sys.argv) > 1:
    filename = sys.argv[1]
else:
    filename = "controls.csv"

passed = 0
failed = 0

with open(filename, newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row["status"] == "pass":
            passed += 1
        else:
            failed += 1
            print("NEEDS ATTENTION:", row["control_id"], row["name"])

total = passed + failed
print(f"{passed} of {total} controls passing")

if failed > 0:
    sys.exit(1)