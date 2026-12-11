# You can convert from one number type to another with int(), float() and complex().

a = 8       # int
b = 3.9     # float
c = 4j      # complex

# convert from int to float:
x = float(a)

# convert from float to int (the decimals are removed, not rounded):
y = int(b)

# convert from int to complex:
z = complex(a)

print(x)
print(y)
print(z)

print(type(x))
print(type(y))
print(type(z))

# Note: you cannot convert a complex number into another number type.
# print(int(c))   # TypeError

# Random numbers

# Python does not have a random() function, but it has a built-in module
# called random that can be used to make random numbers.
# A module is imported with the import keyword.

import random

# randrange(start, stop) returns a number from start up to, but not including, stop.
print(random.randrange(10, 20))

# randint(start, stop) includes both ends.
print(random.randint(1, 6))
