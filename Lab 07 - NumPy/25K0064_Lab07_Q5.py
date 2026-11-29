import numpy as np
# Name: Sarim Raza Ansari | Roll number: 25k0064 | Question: 5
np.random.default_rng(5)
a = np.arange(15).reshape(5, 3)
b = np.arange(6).reshape(3, 2)
product = a @ b
c = np.arange(6).reshape(2, 3)
d = np.arange(6, 12).reshape(2, 3)
elementwise = c * d
print("A shape:", a.shape, "\n", a)
print("B shape:", b.shape, "\n", b)
print("Matrix product shape:", product.shape, "\n", product)
print("C shape:", c.shape, "D shape:", d.shape)
print("Element-wise product shape:", elementwise.shape, "\n", elementwise)
# @ performs matrix multiplication; * multiplies corresponding elements.
