# Python Classes and Objects
# Python is an object oriented programming language.
# Almost everything in Python is an object, with its properties and methods.
# A Class is like an object constructor, or a "blueprint" for creating objects.

# Create a Class
# To create a class, use the keyword class:
class Book:
    pages = 300

# Create Object
# Now we can use the class named Book to create objects:
b1 = Book()
print(b1.pages)
print(type(b1))

# Many objects can be created from one class
b2 = Book()
b2.pages = 120      # changes only b2
print(b1.pages, b2.pages)

# Everything is an object
print(type("hello"))
print(type([1, 2]))
print(type(print))

# The pass Statement
# Class definitions cannot be empty, but if you for some reason have a class definition with no content,
# put in the pass statement to avoid getting an error.
class Placeholder:
    pass

print(Placeholder())
