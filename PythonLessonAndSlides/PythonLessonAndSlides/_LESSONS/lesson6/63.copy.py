# Copy a Dictionary
# You cannot copy a dictionary simply by typing dict2 = dict1, because: dict2 will only be a reference to dict1,
# and changes made in dict1 will automatically also be made in dict2.
dict1 = {"a": 1, "b": 2}
dict2 = dict1

dict1["c"] = 3
print(dict1)
print(dict2)        # dict2 changed too
print(dict1 is dict2)

# There are ways to make a copy, one way is to use the built-in Dictionary method copy().
original = {"x": 10, "y": 20}
copy1 = original.copy()

original["z"] = 30
print(original)
print(copy1)        # copy1 is not affected

# Another way to make a copy is to use the built-in function dict().
copy2 = dict(original)
print(copy2)

# You can also copy with the ** unpacking syntax
copy3 = {**original}
print(copy3)

print(copy1 is original, copy2 is original, copy3 is original)
