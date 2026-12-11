# Tuples are unchangeable, or immutable as it also is called.

# But there is a workaround. You can convert the tuple into a list, change the list, and convert the list back into a tuple.

# Change Tuple Values
t = ("red", "green", "blue")
temp = list(t)
temp[1] = "black"
t = tuple(temp)

print(t)

# Add Items
# Since tuples are immutable, they do not have a built-in append() method, but there are other ways to add items to a tuple.

# 1. Convert into a list: Just like the workaround for changing a tuple, you can convert it into a list, add your item(s), and convert it back into a tuple.
t = ("red", "green", "blue")
temp = list(t)
temp.append("pink")
t = tuple(temp)

print(t)

# 2. Add tuple to a tuple. You are allowed to add tuples to tuples, so if you want to add one item, (or many), create a new tuple with the item(s), and add it to the existing tuple:
t = ("red", "green", "blue")
extra = ("pink",)      # note the comma, it makes a one-item tuple
t += extra

print(t)

# Remove Items
# Note: You cannot remove items in a tuple.
# Tuples are unchangeable, so you cannot remove items from it, but you can use the same workaround as we used for changing and adding tuple items:
t = ("red", "green", "blue")
temp = list(t)
temp.remove("red")
t = tuple(temp)

print(t)

# Or you can delete the tuple completely:
t = ("red", "green", "blue")
del t
# print(t)      # NameError: the tuple no longer exists
