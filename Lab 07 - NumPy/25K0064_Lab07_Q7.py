import numpy as np
# Name: Sarim Raza Ansari | Roll number: 25k0064 | Question: 7
students = np.array([
    ("Ali", 170.5, 2),
    ("Sara", 162.0, 1),
    ("Ahmed", 175.2, 2),
    ("Ayesha", 160.8, 1),
    ("Bilal", 181.4, 3),
    ("Hina", 168.3, 2)
], dtype=[("name", "U20"), ("height", "f4"), ("class", "i4")])
print("Before shape:", students.shape)
print(students)
sorted_students = np.sort(students, order=["class", "height"])
print("After shape:", sorted_students.shape)
print(sorted_students)
