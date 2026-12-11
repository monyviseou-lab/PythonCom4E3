# What is a Module?
# Consider a module to be the same as a code library.
# A file containing a set of functions you want to include in your application.

# Create a Module
# To create a module just save the code you want in a file with the file extension .py
# (see the file mymodule.py in this folder, it contains a function called greeting and a dictionary called person1)

# Use a Module
# Now we can use the module we just created, by using the import statement.
# Note: When using a function from a module, use the syntax: module_name.function_name.
import mymodule

mymodule.greeting("Anna")

# Variables in Module
# The module can contain functions, as already described, but also variables of all types (arrays, dictionaries, objects etc):
age = mymodule.person1["age"]
print(age)

# Naming a Module
# You can name the module file whatever you like, but it must have the file extension .py

# Re-naming a Module
# You can create an alias when you import a module, by using the as keyword:
import mymodule as mx

country = mx.person1["country"]
print(country)

# Import From Module
# You can choose to import only parts from a module, by using the from keyword.
# Note: When importing using the from keyword, do not use the module name when referring to elements in the module.
# Example: person1["age"], not mymodule.person1["age"]
from mymodule import person1

print(person1["name"])

# You can import several names, and rename them too
from mymodule import greeting as say_hi, person1 as p

say_hi("Ben")
print(p["age"])

# Because mymodule was imported (not run directly), the message
# in its  if __name__ == "__main__"  block was NOT printed.
print(__name__)     # this file is the main file, so its name is "__main__"
print(mymodule.__name__)
