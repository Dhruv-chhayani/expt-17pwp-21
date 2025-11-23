# Using Python, compute the Z-transform of the sequence x[n]=cos⁡(wn)u[n].

import sympy as sp

# Define symbols
n, z, omega = sp.symbols('n z omega')

# Define the signal x[n] = cos(omega*n) * u[n]
x_n = sp.cos(omega * n)

# Compute the Z-transform
X_z = sp.summation(x_n * z**(-n), (n, 0, sp.oo))

# Print the result
print("Z-transform of x[n] = cos(ωn) u[n]:")
sp.pprint(X_z, use_unicode=True)

# Simplify the result
X_z_simplified = sp.simplify(X_z)
print("\nSimplified result:")
sp.pprint(X_z_simplified, use_unicode=True)

