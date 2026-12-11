# Unpacking a Tuple
# When we create a tuple, we normally assign values to it. This is called "packing" a tuple:
colors = ("red", "green", "blue")

# But, in Python, we are also allowed to extract the values back into variables. This is called "unpacking":
(first, second, third) = colors

print(first)
print(second)
print(third)

# Note: The number of variables must match the number of values in the tuple, if not, you must use an asterisk to collect the remaining values as a list.

# Using Asterisk *
# If the number of variables is less than the number of values, you can add an * to the variable name and the values will be assigned to the variable as a list:
colors = ("red", "green", "blue", "pink", "gray")

(first, second, *others) = colors

print(first)
print(second)
print(others)

# If the asterisk is added to another variable name than the last, Python will assign values to the variable until the number of values left matches the number of variables left.
colors = ("red", "orange", "yellow", "lime", "blue")

(first, *middle, last) = colors

print(first)
print(middle)
print(last)

# The parentheses are optional, and unpacking works with lists too
x, y = (10, 20)
print(x, y)

a, b, c = [1, 2, 3]
print(a, b, c)

# Swap two variables with tuple packing and unpacking
x, y = y, x
print(x, y)

# Ignore a value with _
name, _, city = ("Sam", 30, "Rome")
print(name, city)
