# Python Inner Classes
# An inner class is a class defined inside another class.
# The inner class can be used to group classes that belong together, which makes the code cleaner.

# Create an inner class inside Library, and use it:
class Library:
    def __init__(self, name):
        self.name = name
        self.shelf = self.Shelf("Science")      # create an inner object

    class Shelf:
        def __init__(self, topic):
            self.topic = topic
            self.books = []

        def add(self, title):
            self.books.append(title)

lib = Library("City Library")
lib.shelf.add("Physics 101")
lib.shelf.add("Biology 101")
print(lib.name, lib.shelf.topic, lib.shelf.books)

# Access the inner class directly through the outer class
s = Library.Shelf("History")
s.add("Ancient Egypt")
print(s.books)

# Several inner objects
class Car:
    def __init__(self, brand):
        self.brand = brand
        self.engine = self.Engine(150)
        self.wheels = [self.Wheel(17) for _ in range(4)]

    class Engine:
        def __init__(self, hp):
            self.hp = hp

    class Wheel:
        def __init__(self, size):
            self.size = size

c = Car("Toyota")
print(c.brand, c.engine.hp, len(c.wheels), c.wheels[0].size)

# Another way to group objects: an object that holds other objects (composition)
class Team:
    def __init__(self, name):
        self.name = name
        self.members = []

    def add(self, member):
        self.members.append(member)

class Member:
    def __init__(self, name):
        self.name = name

t = Team("Alpha")
t.add(Member("Dara"))
t.add(Member("Sok"))
print(t.name, [m.name for m in t.members])
