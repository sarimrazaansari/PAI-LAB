# Name: Sarim Raza Ansari
# Roll number: 25K0064
filename = input("File name: ")
try:
    with open(filename, encoding="utf-8") as f:
        text = f.read()
    print("Characters:", len(text))
    print("Words:", len(text.split()))
    print("Lines:", len(text.splitlines()))
except FileNotFoundError:
    print("File not found.")
except PermissionError:
    print("Permission denied.")
except UnicodeDecodeError:
    print("File is not valid UTF-8 text.")
except OSError as err:
    print("File error:", err)
