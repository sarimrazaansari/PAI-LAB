# Name: Sarim Raza Ansari
# Roll number: 25K0064
filename = input("File name: ")
old = input("Word or phrase to replace: ")
new = input("Replacement: ")
if not old:
    print("Search text cannot be empty.")
else:
    try:
        with open(filename, encoding="utf-8") as f:
            content = f.read()
        count = content.count(old)
        content = content.replace(old, new)
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        print("Replacements made:", count)
    except FileNotFoundError:
        print("File not found.")
    except PermissionError:
        print("Permission denied.")
    except OSError as err:
        print("File error:", err)
