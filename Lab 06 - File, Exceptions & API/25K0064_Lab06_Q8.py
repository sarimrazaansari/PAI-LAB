# Name: Sarim Raza Ansari
# Roll number: 25K0064
while True:
    try:
        a = float(input("First number: "))
        b = float(input("Second number: "))
        result = a / b
        print("Result:", result)
        break
    except ValueError:
        print("Enter valid numbers.")
    except ZeroDivisionError:
        print("The second number cannot be zero.")
