import numpy as np
import time
# Name: Sarim Raza Ansari | Roll number: 25k0064 | Question: 10
n = 500_000
left_list = list(range(n))
right_list = list(range(n, 2*n))
start = time.perf_counter()
loop_result = [left_list[i] * right_list[i] for i in range(n)]
loop_time = time.perf_counter() - start
left = np.arange(n)
right = np.arange(n, 2*n)
print("Left shape:", left.shape, "Right shape:", right.shape)
start = time.perf_counter()
numpy_result = left * right
numpy_time = time.perf_counter() - start
print("Loop time:", loop_time)
print("NumPy time:", numpy_time)
print("Speed-up:", loop_time / numpy_time if numpy_time else float("inf"))
print("Agreement:", np.allclose(loop_result, numpy_result))
