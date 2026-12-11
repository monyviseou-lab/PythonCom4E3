# Python Polymorphism
# The word "polymorphism" means "many forms", and in programming it refers to methods/functions/operators
# with the same name that can be executed on many objects or classes.

# Function Polymorphism
# An example of a Python function that can be used on different objects is the len() function.
print(len("Python"))
print(len([1, 2, 3]))
print(len({"a": 1, "b": 2}))

# Operator polymorphism
print(3 + 4)
print("3" + "4")
print([3] + [4])

# Class Polymorphism
# Polymorphism is often used in Class methods, where we can have multiple classes with the same method name.
class Circle:
    def __init__(self, r):
        self.r = r

    def area(self):
        return round(3.14159 * self.r ** 2, 2)

class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

class Triangle:
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return self.base * self.height / 2

# The same loop works for every class, because each has an area() method:
for shape in (Circle(2), Square(3), Triangle(4, 5)):
    print(type(shape).__name__, shape.area())

# Inheritance Class Polymorphism
# What about classes with child classes with the same name? Child classes inherit properties and methods
# from the parent, but can override them:
class Instrument:
    def play(self):
        print("Some sound")

class Drum(Instrument):
    def play(self):
        print("Boom")

class Flute(Instrument):
    def play(self):
        print("Tweet")

class Silent(Instrument):
    pass            # inherits play()

for inst in (Drum(), Flute(), Silent()):
    inst.play()

# Special methods: make your own class work with + and len()
class Basket:
    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)

    def __add__(self, other):
        return Basket(self.items + other.items)

    def __eq__(self, other):
        return self.items == other.items

b = Basket(["apple"]) + Basket(["mango", "kiwi"])
print(len(b), b.items)
print(Basket([1]) == Basket([1]))
