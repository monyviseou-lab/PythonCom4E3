# Removing Items
# There are several methods to remove items from a dictionary.

# The pop() method removes the item with the specified key name:
laptop = {
    "brand": "Dell",
    "model": "XPS",
    "year": 2021,
    "ram": 16
}
removed = laptop.pop("model")
print(laptop)
print(removed)      # pop() returns the removed value

# pop() with a default value does not raise an error when the key is missing
print(laptop.pop("weight", "no such key"))

# The popitem() method removes the last inserted item (in versions before 3.7, a random item is removed instead):
laptop = {
    "brand": "Dell",
    "model": "XPS",
    "year": 2021,
    "ram": 16
}
last = laptop.popitem()
print(laptop)
print(last)         # popitem() returns the removed (key, value) pair

# The del keyword removes the item with the specified key name:
laptop = {
    "brand": "Dell",
    "model": "XPS",
    "year": 2021
}
del laptop["model"]
print(laptop)

# The del keyword can also delete the dictionary completely:
del laptop
# print(laptop)     # NameError: "laptop" no longer exists

# The clear() method empties the dictionary:
laptop = {
    "brand": "Dell",
    "model": "XPS",
    "year": 2021
}
laptop.clear()
print(laptop)
