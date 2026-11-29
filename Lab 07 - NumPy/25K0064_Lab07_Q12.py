import numpy as np
# Name: Sarim Raza Ansari | Roll number: 25k0064 | Question: 12
coefficients = np.array([[3.0, 2.0, -1.0], [2.0, -2.0, 4.0], [-1.0, 0.5, -1.0]])
constants = np.array([10.0, -2.0, 0.0])
solution = np.linalg.solve(coefficients, constants)
print("Coefficient matrix shape:", coefficients.shape, "\n", coefficients)
print("Constants shape:", constants.shape, constants)
print("Solution shape:", solution.shape, solution)
print("Substitution result:", coefficients @ solution)
print("Matches constants:", np.allclose(coefficients @ solution, constants))
print("Determinant:", np.linalg.det(coefficients))
print("Inverse:\n", np.linalg.inv(coefficients))
# A zero determinant means the matrix is singular, so it has no inverse and the system may not have a unique solution.
