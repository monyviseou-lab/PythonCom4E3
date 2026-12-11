# Sets are used to store multiple items in a single variable.

# Set is one of 4 built-in data types in Python used to store collections of data,
# the other 3 are List, Tuple, and Dictionary, all with different qualities and usage.

# A set is a collection which is unordered, unchangeable*, and unindexed.
# * Note: Set items are unchangeable, but you can remove items and add new items.

# Sets are written with curly brackets.
animals = {"cat", "dog", "bird"}
print(animals)      # the order can be different every time you run it

# Note: Sets are unordered, so you cannot be sure in which order the items will appear.

# Set Items
# Set items are unordered, unchangeable, and do not allow duplicate values.

# Unordered
# Unordered means that the items in a set do not have a defined order.
# Set items can appear in a different order every time you use them, and cannot be referred to by index or key.

# Unchangeable
# Set items are unchangeable, meaning that we cannot change the items after the set has been created.
# Once a set is created, you cannot change its items, but you can remove items and add new items.

# Duplicates Not Allowed
# Sets cannot have two items with the same value.
animals = {"cat", "dog", "bird", "cat", "dog"}
print(animals)

# Note: The values True and 1 are considered the same value in sets, and are treated as duplicates:
mixed = {"cat", "dog", True, 1, 2}
print(mixed)

# Note: The values False and 0 are considered the same value in sets, and are treated as duplicates:
mixed = {"cat", "dog", False, True, 0}
print(mixed)

# Get the Length of a Set
print(len(animals))

# Set Items - Data Types
# Set items can be of any data type:
set1 = {"cat", "dog", "bird"}
set2 = {1, 5, 7, 9, 3}
set3 = {True, False, False}

# A set can contain different data types:
set4 = {"abc", 34, True, 40, "male"}
print(set3)

# From Python's perspective, sets are defined as objects with the data type 'set':
print(type(set4))

# The set() Constructor
s = set(("a", "b", "c"))   # note the double round-brackets
print(s)

# An empty set must be made with set(), because {} makes an empty dictionary
empty_set = set()
empty_dict = {}
print(type(empty_set))
print(type(empty_dict))

# Removing duplicates from a list with a set
numbers = [1, 2, 2, 3, 3, 3]
print(list(set(numbers)))
