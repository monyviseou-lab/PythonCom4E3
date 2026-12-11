# Python Inheritance
# Inheritance allows us to define a class that inherits all the methods and properties from another class.
# Parent class is the class being inherited from, also called base class.
# Child class is the class that inherits from another class, also called derived class.

# Create a Parent Class
# Any class can be a parent class, so the syntax is the same as creating any other class:
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(self.name + " is eating")

a = Animal("Generic")
a.eat()

# Create a Child Class
# To create a class that inherits the functionality from another class, send the parent class as a parameter
# when creating the child class:
class Bird(Animal):
    pass

# Now the Bird class has the same properties and methods as the Animal class.
b = Bird("Tweety")
b.eat()

# Check the relationship
print(isinstance(b, Bird))
print(isinstance(b, Animal))
print(isinstance(a, Bird))
print(issubclass(Bird, Animal))

# Add Properties and Methods
# The __init__() of the child REPLACES the parent __init__(). To keep the parent's, call it:
class Fish(Animal):
    def __init__(self, name, depth):
        Animal.__init__(self, name)     # call parent __init__
        self.depth = depth

    def swim(self):
        print(self.name + " swims at " + str(self.depth) + "m")

f = Fish("Nemo", 5)
f.eat()
f.swim()

# Multiple inheritance: a class can have more than one parent
class Flyer:
    def fly(self):
        print("Flying")

class Swimmer:
    def swim(self):
        print("Swimming")

class Duck(Flyer, Swimmer):
    pass

d = Duck()
d.fly()
d.swim()
print(Duck.__mro__)     # the order Python searches for methods
