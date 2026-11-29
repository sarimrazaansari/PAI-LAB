# Name: Sarim Raza Ansari
# Roll number: 25K0064
import csv
import json

try:
    with open("students.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    csv_count = len(rows)
    with open("students.json", "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)
    with open("students.json", encoding="utf-8") as f:
        loaded = json.load(f)
    json_count = len(loaded)
    with open("students_report.txt", "w", encoding="utf-8") as f:
        for student in loaded:
            f.write(", ".join(f"{key}: {value}" for key, value in student.items()) + "\\n")
    with open("students_report.txt", encoding="utf-8") as f:
        report_count = sum(1 for line in f)
    print("CSV records:", csv_count)
    print("JSON records:", json_count)
    print("Report records:", report_count)
    print("Counts identical:", csv_count == json_count == report_count)
except FileNotFoundError:
    print("students.csv not found.")
except PermissionError:
    print("Permission denied.")
except (OSError, csv.Error, json.JSONDecodeError) as err:
    print("Conversion error:", err)
