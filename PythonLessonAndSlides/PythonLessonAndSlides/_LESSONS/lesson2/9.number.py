# A float can also be written in scientific notation.

# The letter e (or E) stands for "times 10 to the power of".

small = 5e3        # 5 * 10^3  = 5000.0
medium = 2E5       # 2 * 10^5  = 200000.0
tiny = -4.2e-7     # -4.2 * 10^-7

print(small)
print(medium)
print(tiny)

print(type(small))
print(type(medium))
print(type(tiny))

# complex numbers are written with "j" as the imaginary part.

p = 2 + 7j
q = 9j
r = -3j

print(p)
print(type(p))
print(type(q))
print(type(r))

# You can read the two parts of a complex number with .real and .imag
print(p.real)
print(p.imag)
