# None is a special constant in Python that represents the absence of a value or a null value.
# It is an object of its own datatype, the NoneType.

# You can assign None to any variable, but you can not create other NoneType objects.
# Variables can hold None to show that they have no value, or that they have not been set yet.

# Assign the value None to a variable and display it:
result = None
print(result)

# Check the data type of None
print(type(result))

# Compare to None
# Use the identity operators is and is not to compare with None, not ==.
answer = None

if answer is None:
    print("No answer yet")
else:
    print("The answer is ready")

# is not
answer = 42

if answer is not None:
    print("The answer is ready")
else:
    print("No answer yet")

# None is False in a boolean context
print(bool(None))

if not None:
    print("None counts as False")

# None is not the same as 0, "" or []
print(None == 0)
print(None == "")
print(None == [])
print(None is None)


# Functions and None
# A function that does not have a return statement returns None:
def do_nothing():
    x = 5


value = do_nothing()
print(value)


# None is often used as a default value, to show "nothing was given"
def greet(name=None):
    if name is None:
        print("Hello, stranger")
    else:
        print("Hello,", name)


greet()
greet("Zoe")

# Many methods that change a list in place return None
numbers = [3, 1, 2]
sorted_result = numbers.sort()
print(sorted_result)
print(numbers)
