# The __init__() Function
# The examples above are classes and objects in their simplest form, and are not really useful in real life applications.
# To understand the meaning of classes we have to understand the built-in __init__() function.
# All classes have a function called __init__(), which is always executed when the class is being initiated.
# Use the __init__() function to assign values to object properties, or other operations that are necessary
# to do when the object is being created.

# Create a class named Dog, use __init__() to assign values for name and breed:
class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

d1 = Dog("Rex", "Labrador")
print(d1.name)
print(d1.breed)

# Note: The __init__() function is called automatically every time the class is being used to create a new object.

# Default values
# Parameters of __init__() can have default values, like any function:
class Light:
    def __init__(self, color="white", on=False):
        self.color = color
        self.on = on

print(Light().color, Light().on)
print(Light("red", True).color)
print(Light(on=True).on)

# Properties can also be calculated inside __init__()
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.area = width * height

print(Rectangle(4, 5).area)
