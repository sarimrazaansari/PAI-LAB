# Name: Sarim Raza Ansari
# Roll number: 25K0064
from datetime import datetime

levels = {"INFO": 0, "WARNING": 0, "ERROR": 0}
errors = []
try:
    with open("application.log", "w", encoding="utf-8") as f:
        f.write("2026-10-10 09:00:00 INFO Application started\\n")
        f.write("2026-10-10 09:02:00 WARNING Low disk space\\n")
        f.write("2026-10-10 09:03:00 ERROR Could not open file\\n")
        f.write("2026-10-11 10:15:00 INFO User logged in\\n")
        f.write("2026-10-11 10:16:00 ERROR Database unavailable\\n")
        f.write("malformed line\\n")
    date_wanted = input("Date to display (YYYY-MM-DD): ")
    with open("application.log", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split(maxsplit=3)
            if len(parts) != 4:
                print("Skipping malformed line:", line.strip())
                continue
            date, time, level, message = parts
            try:
                datetime.strptime(date, "%Y-%m-%d")
                datetime.strptime(time, "%H:%M:%S")
            except ValueError:
                print("Skipping malformed date/time:", line.strip())
                continue
            if level not in levels:
                print("Skipping unknown level:", line.strip())
                continue
            levels[level] += 1
            if level == "ERROR":
                errors.append(message)
            if date == date_wanted:
                print("Date match:", line.strip())
    print("Level counts:", levels)
    print("First ERROR:", errors[0] if errors else "None")
    print("Last ERROR:", errors[-1] if errors else "None")
except OSError as err:
    print("Log file error:", err)
