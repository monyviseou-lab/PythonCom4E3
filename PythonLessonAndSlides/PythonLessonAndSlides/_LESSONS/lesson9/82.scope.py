# A variable is only available from inside the region it is created. This is called scope.

# Local Scope
# A variable created inside a function belongs to the local scope of that function, and can only be used inside that function.
def show_local():
    y = 500
    print(y)


show_local()
# print(y)      # NameError: y exists only inside the function


# A function inside a function can use the variables of the outer function
def outer_func():
    y = 500

    def inner_func():
        print(y)

    inner_func()


outer_func()

# Global Scope
# A variable created in the main body of the Python code is a global variable and belongs to the global scope.
# Global variables are available from within any scope, global and local.
z = 500


def show_global():
    print(z)


show_global()
print(z)

# Naming Variables
# If you operate with the same variable name inside and outside of a function, Python will treat them as two separate variables,
# one available in the global scope (outside the function) and one available in the local scope (inside the function):
z = 500


def same_name():
    z = 20
    print(z)


same_name()
print(z)        # still 500

# The global Keyword
# If you need to create a global variable, but are stuck in the local scope, you can use the global keyword.
# The global keyword makes the variable global.
def make_global():
    global counter
    counter = 100


make_global()
print(counter)

# Also, use the global keyword if you want to make a change to a global variable inside a function.
level = 1


def level_up():
    global level
    level = 2


level_up()
print(level)

# The nonlocal Keyword
# The nonlocal keyword is used to work with variables inside nested functions.
# It makes the variable belong to the outer function, so the inner function can change it.
def outer_nonlocal():
    word = "Jane"

    def inner_nonlocal():
        nonlocal word
        word = "hello"

    inner_nonlocal()
    return word


print(outer_nonlocal())

# The LEGB Rule
# Python looks for a name in this order: Local, Enclosing, Global, Built-in.
name = "global"


def outer():
    name = "enclosing"

    def inner():
        name = "local"
        print("Inner:", name)

    inner()
    print("Outer:", name)


outer()
print("Global:", name)
