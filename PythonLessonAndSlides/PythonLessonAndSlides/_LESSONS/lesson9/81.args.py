# *args and **kwargs
# By default, a function must be called with the correct number of arguments.
# If you do not know how many arguments will be passed, add * or ** before the parameter name.

# Arbitrary Arguments, *args
# *args collects any number of extra positional arguments into a TUPLE.
def third_child(*kids):
    print("The youngest child is " + kids[2])


third_child("Ann", "Bob", "Cid")


# *args is a tuple
def inspect(*args):
    print("Type:", type(args))
    print("First argument:", args[0])
    print("Second argument:", args[1])
    print("All arguments:", args)


inspect("Ann", "Bob", "Cid")


# Combining regular parameters with *args
# Regular parameters come first, the rest go into *args.
def greet_all(greeting, *names):
    for name in names:
        print(greeting, name)


greet_all("Hello", "Ann", "Bob", "Cid")


# Add any number of values
def add_all(*numbers):
    total = 0
    for n in numbers:
        total += n
    return total


print(add_all(1, 2, 3))
print(add_all(10, 20, 30, 40))
print(add_all(5))
print(add_all())


# Arbitrary Keyword Arguments, **kwargs
# **kwargs collects any number of extra keyword arguments into a DICTIONARY.
def show_last_name(**kid):
    print("His last name is " + kid["lname"])


show_last_name(fname="Tom", lname="Jones")


def inspect_kw(**data):
    print("Type:", type(data))
    print("Name:", data["name"])
    print("Age:", data["age"])
    print("All data:", data)


inspect_kw(name="Tom", age=41, city="Cork")


# Combining regular parameters with **kwargs
def profile(username, **details):
    print("Username:", username)
    print("Additional details:")
    for key, value in details.items():
        print(" ", key + ":", value)


profile("tom99", age=41, city="Cork", hobby="chess")


# Combining *args and **kwargs
# The order is: regular parameters, *args, **kwargs
def show_all(title, *args, **kwargs):
    print("Title:", title)
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)


show_all("User Info", "Ann", "Bob", age=25, city="Oslo")


# Unpacking Arguments
# In a function CALL, * and ** do the opposite: they unpack a list or a dictionary into separate arguments.
def add3(a, b, c):
    return a + b + c


values = [4, 5, 6]
print(add3(*values))        # same as add3(4, 5, 6)


def hello_name(fname, lname):
    print("Hello", fname, lname)


person = {"fname": "Tom", "lname": "Jones"}
hello_name(**person)        # same as hello_name(fname="Tom", lname="Jones")
