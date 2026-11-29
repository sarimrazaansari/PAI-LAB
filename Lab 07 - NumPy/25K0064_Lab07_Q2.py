import numpy as np
# Name: Sarim Raza Ansari | Roll number: 25k0064 | Question: 2
np.random.default_rng(2)

a = np.arange(1, 20, 2).reshape(3, 3)

print("Array:", a, "shape:", a.shape)
print("Using nditer:")

for value in np.nditer(a):
    print(value)

print("Vectorized print:")
print(a)
# nditer visits elements one at a time; printing the array displays all values through NumPy's vectorized representation.
