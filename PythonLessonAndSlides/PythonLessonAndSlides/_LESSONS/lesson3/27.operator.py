# Arithmetic operators are used with numeric values to perform common mathematical operations:

# +     Addition            x + y
# -     Subtraction         x - y
# *     Multiplication      x * y
# /     Division            x / y
# %     Modulus             x % y
# **    Exponentiation      x ** y
# //    Floor division      x // y

x = 17
y = 5

print(x + y)    # 22
print(x - y)    # 12
print(x * y)    # 85
print(x / y)    # 3.4
print(x % y)    # 2
print(x ** y)   # 1419857
print(x // y)   # 3

# Division always returns a float
print(10 / 2)

# Floor division rounds the result down to the nearest whole number
print(23 // 4)
print(-23 // 4)     # rounds down, so it goes towards negative infinity

# Modulus returns the remainder of a division
print(23 % 4)
print(8 % 2)        # 0 means 8 is even
