# Built-in Modules
# There are several built-in modules in Python, which you can import whenever you like.

# Import and use the platform module:
import platform

x = platform.system()
print(x)

# Using the dir() Function
# There is a built-in function to list all the function names (or variable names) in a module. The dir() function:
# List all the defined names belonging to the platform module (there are many, so we only show the first few):
names = dir(platform)
print(names[:5])
print(len(names) > 5)

# Note: The dir() function can be used on all modules, also the ones you create yourself.
import mymodule

print([n for n in dir(mymodule) if not n.startswith("__")])

# Some useful built-in modules:
# math        mathematical functions
# random      random numbers
# datetime    dates and times
# json        work with JSON data
# re          regular expressions
# os          talk to the operating system
# sys         information about the Python interpreter

import sys
import os

print(sys.version_info.major)
print(os.name)

# Import only what you need from a built-in module
from math import sqrt, pi

print(sqrt(81))
print(round(pi, 4))

# Where does Python look for modules? In the folders listed in sys.path
print(type(sys.path))
