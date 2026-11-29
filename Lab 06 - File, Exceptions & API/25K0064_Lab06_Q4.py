# Name: Sarim Raza Ansari
# Roll number: 25K0064
name = input("Name: ")
cnic = input("CNIC number: ")
age = input("Age: ")
salary = input("Salary: ")
contact = input("Contact number: ")
try:
    with open("employee.txt", "w", encoding="utf-8") as f:
        f.write(f"Name: {name}\\nCNIC: {cnic}\\nAge: {age}\\nSalary: {salary}\\n")
    # Using 'w' in the second step would erase the existing biodata instead of preserving it.
    with open("employee.txt", "a", encoding="utf-8") as f:
        f.write(f"Contact: {contact}\\n")
    with open("employee.txt", encoding="utf-8") as f:
        print(f.read())
except OSError as err:
    print("File error:", err)
