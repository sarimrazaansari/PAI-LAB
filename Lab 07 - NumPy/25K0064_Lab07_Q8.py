import numpy as np
# Name: Sarim Raza Ansari | Roll number: 25k0064 | Question: 8
rng = np.random.default_rng(8)
a = rng.integers(1, 101, size=(6, 6))
print("Matrix shape:", a.shape, "\n", a)
print("Corners:", a[np.ix_([0, -1], [0, -1])], "shape:", a[np.ix_([0, -1], [0, -1])].shape)
border_mask = np.ones(a.shape, dtype=bool)
border_mask[1:-1, 1:-1] = False
border = a[border_mask]
print("Border shape:", border.shape, "\n", border)
diagonal = np.diag(a)
print("Diagonal shape:", diagonal.shape, diagonal)
even = a[a % 2 == 0]
print("Even values shape:", even.shape, even)
changed = np.where(a > 50, 0, a)
print("Changed shape:", changed.shape, "\n", changed)
