# Remove Specified Item
# The remove() method removes the specified item:
drinks = ["tea", "coffee", "juice", "milk"]
drinks.remove("coffee")
print(drinks)

# If there are more than one item with the specified value, the remove() method removes the first occurrence:
drinks = ["tea", "coffee", "juice", "coffee", "milk"]
drinks.remove("coffee")
print(drinks)

# Remove Specified Index
# The pop() method removes the specified index:
drinks = ["tea", "coffee", "juice", "milk"]
removed = drinks.pop(2)
print(drinks)
print(removed)      # pop() also returns the removed item

# If you do not specify the index, the pop() method removes the last item:
drinks = ["tea", "coffee", "juice", "milk"]
drinks.pop()
print(drinks)

# The del keyword also removes the specified index:
drinks = ["tea", "coffee", "juice", "milk"]
del drinks[0]
print(drinks)

# The del keyword can also delete the list completely:
drinks = ["tea", "coffee", "juice", "milk"]
del drinks
# print(drinks)     # NameError: the list no longer exists

# Clear the List
# The clear() method empties the list.
# The list still remains, but it has no content.
drinks = ["tea", "coffee", "juice", "milk"]
drinks.clear()
print(drinks)
