# Arguments
# Information can be passed into functions as arguments.
# Arguments are specified after the function name, inside the parentheses, separated by a comma.
def greet(first_name):
    print("Hi, " + first_name + " Smith")


greet("Anna")
greet("Ben")
greet("Carl")

# Parameters or Arguments?
# A parameter is the variable listed inside the parentheses in the function definition.
# An argument is the value that is sent to the function when it is called.


def welcome(name):      # name is a parameter
    print("Welcome", name)


welcome("Dina")         # "Dina" is an argument


# Number of Arguments
# By default, a function must be called with the correct number of arguments.
# If your function expects 2 arguments, you have to call it with 2 arguments, not more, and not less.
def full_name(first, last):
    print(first + " " + last)


full_name("Anna", "Smith")

# Calling it with the wrong number of arguments gives an error:
# full_name("Anna")     # TypeError: missing 1 required positional argument: 'last'


# Default Parameter Value
# If we call the function without an argument, it uses the default value.
def welcome_default(name="friend"):
    print("Welcome", name)


welcome_default("Eli")
welcome_default()
welcome_default("Fay")


def from_country(country="Japan"):
    print("I am from", country)


from_country("Peru")
from_country()


# Keyword Arguments
# You can also send arguments with the key = value syntax.
# This way the order of the arguments does not matter.
def describe_pet(animal, name):
    print("I have a", animal)
    print("My", animal + "'s name is", name)


describe_pet(animal="cat", name="Milo")
describe_pet(name="Milo", animal="cat")

# Positional Arguments
# When you call a function without keywords, the arguments are positional, so the order matters.
describe_pet("cat", "Milo")
describe_pet("Milo", "cat")     # the wrong order gives a silly result


# Mixing Positional and Keyword Arguments
# You can mix both styles, but the positional arguments must come first.
def describe_pet2(animal, name, age):
    print("I have a", age, "year old", animal, "named", name)


describe_pet2("cat", name="Milo", age=3)
# describe_pet2(animal="cat", "Milo", 3)    # SyntaxError: positional argument follows keyword argument
