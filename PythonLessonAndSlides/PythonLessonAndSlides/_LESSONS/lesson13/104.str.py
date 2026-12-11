# The __str__() Function
# The __str__() function controls what should be returned when the class object is represented as a string.
# If the __str__() function is not set, the string representation of the object is returned:
class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

d1 = Dog("Rex", "Labrador")
print(d1)       # <__main__.Dog object at 0x...>

# The string representation of an object WITH the __str__() function:
class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def __str__(self):
        return f"{self.name} the {self.breed}"

d1 = Dog("Rex", "Labrador")
print(d1)
print(str(d1))
print(f"My dog is {d1}")

# __repr__()
# __repr__() is the "developer" version, used when an object is shown in a list or in the console.
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

p = Point(3, 4)
print(p)            # uses __str__
print([p, p])       # uses __repr__
print(repr(p))
