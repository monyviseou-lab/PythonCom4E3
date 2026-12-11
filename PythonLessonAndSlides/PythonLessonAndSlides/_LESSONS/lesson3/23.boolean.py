# Booleans represent one of two values: True or False.

# In programming you often need to know if an expression is True or False.
# You can evaluate any expression in Python, and get one of two answers, True or False.

# When you compare two values, the expression is evaluated and Python returns the Boolean answer:
print(20 > 15)
print(20 == 15)
print(20 < 15)

# Store the result in a variable
is_adult = 18 >= 18
print(is_adult)
print(type(is_adult))

# When you run a condition in an if statement, Python returns True or False:
a = 150
b = 75

if a > b:
    print("a is greater than b")
else:
    print("a is not greater than b")
