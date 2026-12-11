# Add Items
# Once a set is created, you cannot change its items, but you can add new items.
# To add one item to a set use the add() method.
animals = {"cat", "dog", "bird"}
animals.add("horse")
print(animals)

# Add Sets
# To add items from another set into the current set, use the update() method.
farm = {"cow", "pig", "sheep"}
animals.update(farm)
print(animals)

# Add Any Iterable
# The object in the update() method does not have to be a set, it can be any iterable object (tuples, lists, dictionaries etc.).
animals = {"cat", "dog", "bird"}
more = ["fish", "turtle"]
animals.update(more)
print(animals)

animals.update(("ant", "bee"))
print(animals)

# Adding an item that is already there changes nothing
animals.add("cat")
print(len(animals))
