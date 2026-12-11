# Identity operators are used to compare the objects, not if they are equal,
# but if they are actually the same object, with the same memory location:

# is        Returns True if both variables are the same object         x is y
# is not    Returns True if both variables are not the same object     x is not y

x = ["red", "green"]
y = ["red", "green"]
z = x

print(x is z)       # True, z points to the same object as x
print(x is y)       # False, y is a different object with the same content
print(x == y)       # True, the content is equal

print(x is not y)
print(x is not z)

# Difference Between is and ==

# is  - checks if both variables point to the same object in memory
# ==  - checks if the values of both variables are equal
a = [10, 20, 30]
b = [10, 20, 30]

print(a == b)
print(a is b)

# id() shows the memory identity of an object
print(id(a) == id(b))
print(id(x) == id(z))

# Because z and x are the same object, changing one changes the other
z.append("blue")
print(x)

# Use "is" to compare with None
value = None
print(value is None)
