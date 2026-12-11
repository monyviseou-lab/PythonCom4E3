# Comparison operators are used to compare two values:

# ==    Equal                       x == y
# !=    Not equal                   x != y
# >     Greater than                x > y
# <     Less than                   x < y
# >=    Greater than or equal to    x >= y
# <=    Less than or equal to       x <= y

x = 8
y = 8
z = 12

print(x == y)
print(x != z)
print(x > z)
print(x < z)
print(x >= y)
print(x <= y)

# Comparison also works on strings (compared alphabetically)
print("apple" == "apple")
print("apple" < "banana")
print("Apple" == "apple")    # case-sensitive

# Chaining Comparison Operators

# You can chain multiple comparison operators in one expression:
age = 21

print(18 < age < 65)

# This is the same as:
print(18 < age and age < 65)
