import csv

with open("controls.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["control_id"], row["status"])