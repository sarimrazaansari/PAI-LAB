import numpy as np
# Name: Sarim Raza Ansari | Roll number: 25k0064 | Question: 4
rng = np.random.default_rng(4)
a = rng.choice([2, 5, 9, 10], size=(4, 4))
identity = np.eye(4, dtype=int)
odd = np.arange(1, 32, 2).reshape(4, 4)
result = a @ identity + odd
print("Random matrix shape:", a.shape, "\n", a)
print("Identity shape:", identity.shape, "\n", identity)
print("Odd matrix shape:", odd.shape, "\n", odd)
print("Result shape:", result.shape, "\n", result)
