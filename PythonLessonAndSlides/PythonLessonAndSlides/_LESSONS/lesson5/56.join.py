# Join Sets
# There are several ways to join two or more sets in Python.

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

# Union
# The union() method returns a new set with all items from both sets.
# Duplicates are excluded.
print(a.union(b))

# You can use the | operator instead of the union() method, and you will get the same result.
print(a | b)

# Join Multiple Sets
c = {6, 7}
d = {8, 9}
print(a.union(b, c, d))
print(a | b | c | d)

# Join a Set and a Tuple
# The union() method allows you to join a set with other data types, like lists or tuples.
# The result will be a set.
print(a.union((10, 11)))

# Note: The | operator only allows you to join sets with sets, and not with other data types like you can with the union() method.

# Update
# The update() method inserts all items from one set into another.
# The update() changes the original set, and does not return a new set.
x = {1, 2, 3}
x.update({3, 4, 5})
print(x)

# Intersection
# Keep ONLY the duplicates: the items that exist in both sets.
print(a.intersection(b))
print(a & b)

# The intersection_update() method will also keep ONLY the duplicates, but it will change the original set instead of returning a new set.
a2 = {1, 2, 3, 4}
a2.intersection_update(b)
print(a2)

# Difference
# The difference() method will return a new set that will contain only the items from the first set that are not present in the other set.
print(a.difference(b))
print(a - b)

# The difference_update() method will also keep the items from the first set that are not in the other set, but it will change the original set.
a3 = {1, 2, 3, 4}
a3.difference_update(b)
print(a3)

# Symmetric Differences
# The symmetric_difference() method will keep only the elements that are NOT present in both sets.
print(a.symmetric_difference(b))
print(a ^ b)

# The symmetric_difference_update() method will also keep all but the duplicates, but it will change the original set.
a4 = {1, 2, 3, 4}
a4.symmetric_difference_update(b)
print(a4)
