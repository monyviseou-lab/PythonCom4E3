# Modify Object Properties
# You can modify properties on objects like this:
class Phone:
    def __init__(self, brand, battery):
        self.brand = brand
        self.battery = battery

p1 = Phone("Nokia", 100)
p1.battery = 80
print(p1.battery)

# Delete Object Properties
# You can delete properties on objects by using the del keyword:
del p1.battery
# print(p1.battery)     # AttributeError: 'Phone' object has no attribute 'battery'

# Delete Objects
# You can delete objects by using the del keyword:
del p1
# print(p1)             # NameError: name 'p1' is not defined

# Add a new property to one object
p2 = Phone("Samsung", 55)
p2.color = "blue"
print(p2.color)

# Check, get and set properties with functions
print(hasattr(p2, "color"))
print(hasattr(p2, "weight"))
print(getattr(p2, "brand"))
print(getattr(p2, "weight", "unknown"))     # default value
setattr(p2, "weight", 180)
print(p2.weight)
print(p2.__dict__)      # all properties as a dictionary

# Class Properties vs Object Properties
# A property written in the class body is shared by all objects.
# A property written with self inside a method belongs to one object.
class Cat:
    species = "Felis catus"         # class property

    def __init__(self, name):
        self.name = name            # object property

c1 = Cat("Tom")
c2 = Cat("Kitty")
print(c1.species, c2.species)
Cat.species = "Cat"                 # change for all objects
print(c1.species, c2.species)

# Count objects with a class property
class Counter:
    total = 0

    def __init__(self):
        Counter.total += 1

Counter(); Counter(); Counter()
print(Counter.total)
