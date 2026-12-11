# Evaluate Values and Variables

# The bool() function allows you to evaluate any value, and give you True or False in return.
print(bool("Python"))
print(bool(42))

# Evaluate two variables:
x = "Python"
y = 42

print(bool(x))
print(bool(y))

# Most Values are True

# Almost any value is evaluated to True if it has some sort of content.
# Any string is True, except empty strings.
# Any number is True, except 0.
# Any list, tuple, set, and dictionary are True, except empty ones.
print(bool("abc"))
print(bool(-5))
print(bool(["a", "b", "c"]))
print(bool((1, 2)))
print(bool({"key": "value"}))

# Some Values are False

# In fact, there are not many values that evaluate to False,
# except empty values, such as (), [], {}, "", the number 0, and the value None.
# And of course the value False evaluates to False.
print(bool(False))
print(bool(None))
print(bool(0))
print(bool(0.0))
print(bool(""))
print(bool(()))
print(bool([]))
print(bool({}))

# This is why you can test a value directly in an if statement
items = []

if items:
    print("The list has items")
else:
    print("The list is empty")
