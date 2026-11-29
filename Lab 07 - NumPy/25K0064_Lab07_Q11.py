import numpy as np
# Name: Sarim Raza Ansari | Roll number: 25k0064 | Question: 11
rng = np.random.default_rng(11)
image = rng.integers(0, 256, size=(8, 8), dtype=np.uint8)
print("Original shape:", image.shape, "\n", image)
upside_down = image[::-1, :]
left_right = image[:, ::-1]
rotated = np.rot90(image)
brightened = np.clip(image.astype(np.int16) + 50, 0, 255).astype(np.uint8)
thresholded = np.where(image >= 128, 255, 0).astype(np.uint8)
print("Upside down shape:", upside_down.shape, "\n", upside_down)
print("Left to right shape:", left_right.shape, "\n", left_right)
print("Rotated shape:", rotated.shape, "\n", rotated)
print("Brightened shape:", brightened.shape, "\n", brightened)
print("Thresholded shape:", thresholded.shape, "\n", thresholded)
