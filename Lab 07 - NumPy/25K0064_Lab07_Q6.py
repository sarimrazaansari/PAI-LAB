import numpy as np
# Name: Sarim Raza Ansari | Roll number: 25k0064 | Question: 6
rng = np.random.default_rng(6)
a = rng.random(1000)
stats = np.array([a.mean(), a.var(), a.std()])
print("Array shape:", a.shape)
print("Average, variance, standard deviation:", stats, "shape:", stats.shape)
np.savetxt("Lab07_Q6_stats.txt", stats)
loaded = np.loadtxt("Lab07_Q6_stats.txt")
print("Loaded values:", loaded, "shape:", loaded.shape)
