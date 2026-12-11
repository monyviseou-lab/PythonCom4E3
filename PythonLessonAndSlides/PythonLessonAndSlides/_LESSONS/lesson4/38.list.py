# Append Items
# To add an item to the end of the list, use the append() method:
pets = ["dog", "cat", "rabbit"]
pets.append("hamster")
print(pets)

# Insert Items
# To insert a list item at a specified index, use the insert() method.
# The insert() method inserts an item at the specified index:
pets = ["dog", "cat", "rabbit"]
pets.insert(0, "parrot")
print(pets)

# Note: As a result of the examples above, the lists will now contain 4 items.

# Extend List
# To append elements from another list to the current list, use the extend() method.
pets = ["dog", "cat", "rabbit"]
wild = ["fox", "wolf", "bear"]
pets.extend(wild)
print(pets)

# Add Any Iterable
# The extend() method does not have to append lists, you can add any iterable object (tuples, sets, dictionaries etc.).
pets = ["dog", "cat", "rabbit"]
more_pets = ("fish", "turtle")
pets.extend(more_pets)
print(pets)

# range() is an iterable too
numbers = [1, 2, 3]
numbers.extend(range(10, 13))
print(numbers)

# append() adds ONE item, even if that item is a list
pets = ["dog", "cat"]
pets.append(["fish", "turtle"])
print(pets)
print(len(pets))
