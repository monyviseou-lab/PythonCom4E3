# List comprehension offers a shorter syntax when you want to create a new list based on the values of an existing list.

# Syntax:
# newlist = [expression for item in iterable if condition == True]

# The return value is a new list, leaving the old list unchanged.

# Example: based on a list of names, you want a new list, containing only the names with the letter "e" in it.

names = ["Anna", "Peter", "Eve", "Tom", "Chloe"]

# Without list comprehension you will have to write a for statement with a conditional test inside:
newlist = []

for name in names:
    if "e" in name:
        newlist.append(name)

print(newlist)

# With list comprehension you can do all that with only one line of code:
newlist = [name for name in names if "e" in name]
print(newlist)

# The Condition
# The condition is like a filter that only accepts the items that evaluate to True.
newlist = [name for name in names if name != "Tom"]
print(newlist)

# The condition is optional and can be omitted:
newlist = [name for name in names]
print(newlist)

# The Iterable
# The iterable can be any iterable object, like a list, tuple, set etc.
# The range() function can be used to create an iterable:
newlist = [n for n in range(8)]
print(newlist)

# Same example, but with a condition:
newlist = [n for n in range(8) if n % 2 == 0]
print(newlist)

# The Expression
# The expression is the current item in the iteration, but it is also the outcome, which you can manipulate before it ends up like a list item in the new list:
newlist = [name.upper() for name in names]
print(newlist)

# You can set the outcome to whatever you like:
newlist = ["hi" for name in names]
print(newlist)

# The expression can also contain conditions, not like a filter, but as a way to manipulate the outcome:
newlist = [name if name != "Eve" else "Zoe" for name in names]
print(newlist)

# The expression in the example above says:
# "Return the item if it is not Eve, if it is Eve return Zoe."

# Squares and string lengths
print([n ** 2 for n in range(1, 6)])
print([len(name) for name in names])
