# Name: Sarim Raza Ansari
# Roll number: 25K0064
import json

ages = {"Ali": 23, "Saad": 24, "Salman": 15, "Shams": 25, "Sadiq": 46, "Hammad": 23}
try:
    with open("ages.json", "w", encoding="utf-8") as f:
        json.dump(ages, f, indent=2)
    with open("ages.json", encoding="utf-8") as f:
        loaded = json.load(f)
    oldest = None
    for age in loaded.values():
        if oldest is None or age > oldest:
            oldest = age
    print("Oldest age:", oldest)
    print("Oldest person/people:", [name for name, age in loaded.items() if age == oldest])
    seen = {}
    for name, age in loaded.items():
        if age not in seen:
            seen[age] = []
        seen[age].append(name)
    for age, names in seen.items():
        if len(names) > 1:
            print("Shared age:", age, names)
except (OSError, json.JSONDecodeError) as err:
    print("File/JSON error:", err)
