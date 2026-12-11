# Lists are used to store multiple items in a single variable.

# Lists are one of 4 built-in data types in Python used to store collections of data,
# the other 3 are Tuple, Set, and Dictionary, all with different qualities and usage.

# Lists are created using square brackets:
cities = ["Paris", "Tokyo", "Cairo"]
print(cities)

# List items are ordered, changeable, and allow duplicate values.
# List items are indexed, the first item has index [0], the second item has index [1] etc.

# Ordered
# When we say that lists are ordered, it means that the items have a defined order, and that order will not change.
# If you add new items to a list, the new items will be placed at the end of the list.

# Changeable
# The list is changeable, meaning that we can change, add, and remove items in a list after it has been created.

# Allow Duplicates
# Since lists are indexed, lists can have items with the same value:
cities = ["Paris", "Tokyo", "Cairo", "Paris", "Tokyo"]
print(cities)

# List Length
# To determine how many items a list has, use the len() function:
print(len(cities))

# List items can be of any data type:
list1 = ["red", "green", "blue"]
list2 = [10, 20, 30, 40, 50]
list3 = [True, False, True]

print(list1)
print(list2)
print(list3)

# A list can contain different data types:
list4 = ["abc", 12, True, 3.5, "female"]
print(list4)

# From Python's perspective, lists are defined as objects with the data type 'list':
print(type(list4))

# The list() Constructor
# It is also possible to use the list() constructor when creating a new list.
numbers = list((1, 2, 3))   # note the double round-brackets
print(numbers)

# An empty list
empty = []
print(empty)
print(len(empty))
