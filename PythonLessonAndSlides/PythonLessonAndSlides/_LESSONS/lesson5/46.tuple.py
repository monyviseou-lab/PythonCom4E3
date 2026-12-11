# Tuples are used to store multiple items in a single variable.

# Tuple is one of 4 built-in data types in Python used to store collections of data,
# the other 3 are List, Set, and Dictionary, all with different qualities and usage.

# A tuple is a collection which is ordered and unchangeable.

# Tuples are written with round brackets.
days = ("Mon", "Tue", "Wed")
print(days)

# The round brackets are optional:
days = "Mon", "Tue", "Wed"
print(days)

# Tuple items are ordered, unchangeable, and allow duplicate values.
# Tuple items are indexed, the first item has index [0], the second item has index [1] etc.

# Unchangeable
# Tuples are unchangeable, meaning that we cannot change, add or remove items after the tuple has been created.
# days[0] = "Sun"     # TypeError: 'tuple' object does not support item assignment

# Allow Duplicates
# Since tuples are indexed, they can have items with the same value:
days = ("Mon", "Tue", "Wed", "Mon", "Tue")
print(days)

# Tuple Length
print(len(days))

# Create Tuple With One Item
# To create a tuple with only one item, you have to add a comma after the item, otherwise Python will not recognize it as a tuple.
one = ("sun",)
print(type(one))

# NOT a tuple
not_a_tuple = ("sun")
print(type(not_a_tuple))

# An empty tuple
empty = ()
print(type(empty))

# Tuple items can be of any data type:
tuple1 = ("red", "green", "blue")
tuple2 = (10, 20, 30, 40)
tuple3 = (True, False, True)

# A tuple can contain different data types:
tuple4 = ("abc", 12, True, 3.5, "female")
print(tuple4)

# From Python's perspective, tuples are defined as objects with the data type 'tuple':
print(type(tuple4))

# The tuple() Constructor
# It is also possible to use the tuple() constructor to make a tuple.
t = tuple(("a", "b", "c"))   # note the double round-brackets
print(t)

# A list can be converted into a tuple, and a string is a sequence of characters
print(tuple([1, 2, 3]))
print(tuple("abc"))

# The four collection types:
# List        is ordered and changeable. Allows duplicate members.
# Tuple       is ordered and unchangeable. Allows duplicate members.
# Set         is unordered and unindexed. No duplicate members.
# Dictionary  is ordered (Python 3.7+) and changeable. No duplicate keys.
