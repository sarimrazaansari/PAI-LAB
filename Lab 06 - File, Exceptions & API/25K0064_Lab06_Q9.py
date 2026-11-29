# Name: Sarim Raza Ansari
# Roll number: 25K0064
import csv

source = input("Input CSV file: ")
passed, failed = [], []
fields = ["roll", "name", "subject", "mark"]
try:
    with open(source, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None or not set(fields).issubset(reader.fieldnames):
            raise ValueError("CSV header must contain roll,name,subject,mark")
        for row in reader:
            try:
                if any(row.get(field) is None for field in fields) or any(row.get(field, "") == "" for field in fields):
                    raise ValueError("missing field")
                if int(row["mark"]) >= 50:
                    passed.append(row)
                else:
                    failed.append(row)
            except ValueError:
                print("Skipping malformed row:", row)
    for filename, rows in [("passed.csv", passed), ("failed.csv", failed)]:
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
    print("Passed:", len(passed))
    print("Failed:", len(failed))
except FileNotFoundError:
    print("Input file not found.")
except PermissionError:
    print("Permission denied.")
except (OSError, csv.Error, ValueError) as err:
    print("CSV error:", err)
