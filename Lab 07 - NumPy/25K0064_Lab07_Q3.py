import numpy as np
# Name: Sarim Raza Ansari | Roll number: 25k0064 | Question: 3
np.random.default_rng(3)
a = np.arange(2, 20, 2).reshape(3, 3)
b = a * 4
identity = np.eye(3, dtype=int)
result = b @ identity
print("a shape:", a.shape, "\n", a)
print("Intermediate shape:", b.shape, "\n", b)
print("Identity shape:", identity.shape, "\n", identity)
print("Final shape:", result.shape, "\n", result)
print("Equal:", np.array_equal(result, b))
# Multiplication by the identity matrix leaves a matrix unchanged.
