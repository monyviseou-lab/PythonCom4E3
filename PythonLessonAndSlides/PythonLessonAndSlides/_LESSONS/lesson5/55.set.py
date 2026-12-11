# Remove Item
# To remove an item in a set, use the remove(), or the discard() method.
animals = {"cat", "dog", "bird"}
animals.remove("dog")
print(animals)

# Note: If the item to remove does not exist, remove() will raise an error.
# animals.remove("lion")    # KeyError: 'lion'

# Remove "dog" by using the discard() method:
animals = {"cat", "dog", "bird"}
animals.discard("dog")
print(animals)

# Note: If the item to remove does not exist, discard() will NOT raise an error.
animals.discard("lion")
print(animals)

# You can also use the pop() method to remove an item, but this method will remove a random item,
# so you cannot be sure what item that gets removed.
# The return value of the pop() method is the removed item.
animals = {"cat", "dog", "bird"}
removed = animals.pop()
print(removed)
print(animals)

# Note: Sets are unordered, so when using the pop() method, you do not know which item that gets removed.

# The clear() method empties the set:
animals = {"cat", "dog", "bird"}
animals.clear()
print(animals)

# The del keyword will delete the set completely:
animals = {"cat", "dog", "bird"}
del animals
# print(animals)    # NameError: the set no longer exists
