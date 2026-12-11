# Membership operators are used to test if a sequence is presented in an object:

# in        Returns True if a sequence with the specified value is present in the object        x in y
# not in    Returns True if a sequence with the specified value is not present in the object    x not in y

colors = ["red", "green", "blue"]

# Check if "green" is present in the list
print("green" in colors)

# Check if "yellow" is NOT present in the list
print("yellow" not in colors)

# Membership in strings
sentence = "Learn Python"

print("L" in sentence)
print("learn" in sentence)    # case-sensitive
print("x" not in sentence)
print("Pyth" in sentence)     # works with a part of the string too

# Membership in other sequences
print(3 in (1, 2, 3))
print(9 in range(10))
print("a" in {"a": 1, "b": 2})    # for a dictionary, it checks the keys
