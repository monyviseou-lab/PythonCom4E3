# Join Two Lists
# There are several ways to join, or concatenate, two or more lists in Python.

# One of the easiest ways are by using the + operator.
letters = ["x", "y", "z"]
digits = [7, 8, 9]

combined = letters + digits
print(combined)

# The + operator creates a new list, the originals are unchanged
print(letters)

# Another way to join two lists is by appending all the items from list2 into list1, one by one:
letters = ["x", "y", "z"]
for d in digits:
    letters.append(d)

print(letters)

# Or you can use the extend() method, where the purpose is to add elements from one list to another list:
letters = ["x", "y", "z"]
letters.extend(digits)
print(letters)

# You can also repeat a list with the * operator
print(["go"] * 3)
print([0] * 5)

# Join the items of a list into one string with join() (a string method, see lesson 2)
words = ["Python", "is", "fun"]
print(" ".join(words))
