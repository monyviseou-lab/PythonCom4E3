# Dictionaries are used to store data values in key:value pairs.

# A dictionary is a collection which is ordered*, changeable and do not allow duplicates.
# * As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.

# Dictionaries are written with curly brackets, and have keys and values:
book = {
    "title": "Dune",
    "author": "Frank Herbert",
    "year": 1965
}
print(book)

# Dictionary Items
# Dictionary items are ordered, changeable, and do not allow duplicates.
# Dictionary items are presented in key:value pairs, and can be referred to by using the key name.
print(book["title"])

# Ordered or Unordered?
# When we say that dictionaries are ordered, it means that the items have a defined order, and that order will not change.

# Changeable
# Dictionaries are changeable, meaning that we can change, add or remove items after the dictionary has been created.

# Duplicates Not Allowed
# Dictionaries cannot have two items with the same key.
# Duplicate values will overwrite existing values:
book = {
    "title": "Dune",
    "author": "Frank Herbert",
    "year": 1965,
    "year": 1966
}
print(book)

# Dictionary Length
# To determine how many items a dictionary has, use the len() function:
print(len(book))

# Dictionary Items - Data Types
# The values in dictionary items can be of any data type:
book = {
    "title": "Dune",
    "in_stock": True,
    "pages": 412,
    "genres": ["sci-fi", "adventure"]
}
print(book)

# From Python's perspective, dictionaries are defined as objects with the data type 'dict':
print(type(book))

# The dict() Constructor
# It is also possible to use the dict() constructor to make a dictionary.
person = dict(name="Mia", age=28, country="Spain")
print(person)

# An empty dictionary
empty = {}
print(empty)
print(len(empty))
