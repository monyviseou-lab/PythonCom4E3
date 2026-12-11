# Copy a List
# You cannot copy a list simply by typing list2 = list1, because: list2 will only be a reference to list1,
# and changes made in list1 will automatically also be made in list2.
list1 = ["a", "b", "c"]
list2 = list1

list1.append("d")
print(list1)
print(list2)        # list2 changed too
print(list1 is list2)

# There are ways to make a copy, one way is to use the built-in List method copy().
original = ["x", "y", "z"]
copy1 = original.copy()

original.append("w")
print(original)
print(copy1)        # copy1 is not affected

# Another way to make a copy is to use the built-in method list().
copy2 = list(original)
print(copy2)

# You can also make a copy of a list by using the : (slice) operator.
copy3 = original[:]
print(copy3)

# All three copies are separate objects
print(copy1 is original, copy2 is original, copy3 is original)

# Note: copy(), list() and [:] make a shallow copy.
# Inner lists are still shared between the original and the copy.
nested = [[1, 2], [3, 4]]
shallow = nested.copy()
nested[0].append(99)
print(shallow)
