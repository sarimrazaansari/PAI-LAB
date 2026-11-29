# Name: Sarim Raza Ansari
# Roll number: 25K0064
first = input("Enter first list items separated by commas: ").split(",")
second = input("Enter second list items separated by commas: ").split(",")
first = [item.strip() for item in first]
second = [item.strip() for item in second]
if len(first) != len(second):
    print("The lists must have equal length.")
else:
    result = {}
    for i in range(len(first)):
        result[first[i]] = second[i]
    try:
        with open("paired_dictionary.txt", "w", encoding="utf-8") as f:
            f.write(str(result))
        print(result)
    except OSError as err:
        print("File error:", err)
