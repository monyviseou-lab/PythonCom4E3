# Python has a set of built-in methods that you can use on dictionaries.

# clear()       Removes all the elements from the dictionary
# copy()        Returns a copy of the dictionary
# fromkeys()    Returns a dictionary with the specified keys and value
# get()         Returns the value of the specified key
# items()       Returns a view containing a tuple for each key value pair
# keys()        Returns a view containing the dictionary's keys
# pop()         Removes the element with the specified key
# popitem()     Removes the last inserted key-value pair
# setdefault()  Returns the value of the specified key. If the key does not exist: insert the key, with the specified value
# update()      Updates the dictionary with the specified key-value pairs
# values()      Returns a view of all the values in the dictionary

# fromkeys() - make a dictionary from keys, all with the same value
keys = ("a", "b", "c")
print(dict.fromkeys(keys, 0))
print(dict.fromkeys(keys))      # the value is None when you leave it out

# setdefault() - get the value, or add the key with a default
stock = {"apples": 5, "pears": 2}
print(stock.setdefault("apples", 100))      # key exists, nothing changes
print(stock.setdefault("plums", 100))       # key is missing, so it is added
print(stock)

# Count how often each letter appears with get()
counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1

print(counts)

# Build a dictionary from two lists with zip()
names = ["Ann", "Ben", "Cara"]
ages = [31, 25, 40]
print(dict(zip(names, ages)))

# Merge dictionaries with the | operator (Python 3.9+)
d1 = {"a": 1, "b": 2}
d2 = {"b": 20, "c": 30}
print(d1 | d2)          # the right side wins for the key "b"
