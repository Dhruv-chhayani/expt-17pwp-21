#	Using Python, compute the Z-transform of the sequence x[n]=3^n u[n].

import sympy as sp

# Define symbols
n, z = sp.symbols('n z')

# Define the signal x[n] = 3^n * u[n]
x_n = 3**n   # since u[n] = 1 for n>=0

# Compute the Z-transform
X_z = sp.summation(x_n * z**(-n), (n, 0, sp.oo))

# Print the result
print("Z-transform of x[n] = 3^n u[n]:")
sp.pprint(X_z, use_unicode=True)

# Also simplify the result
X_z_simplified = sp.simplify(X_z)
print("\nSimplified result:")
sp.pprint(X_z_simplified, use_unicode=True)


