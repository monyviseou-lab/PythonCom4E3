# Change Item Value

# To change the value of a specific item, refer to the index number:
colors = ["red", "green", "blue", "yellow"]
colors[1] = "purple"
print(colors)

# Change a Range of Item Values
# To change the value of items within a specific range, define a list with the new values,
# and refer to the range of index numbers where you want to insert the new values:
numbers = [1, 2, 3, 4, 5, 6]
numbers[1:3] = [20, 30]
print(numbers)

# If you insert more items than you replace, the new items will be inserted where you specified,
# and the remaining items will move accordingly:
numbers = [1, 2, 3]
numbers[1:2] = [20, 25]
print(numbers)

# If you insert less items than you replace, the new items will be inserted where you specified,
# and the remaining items will move accordingly:
numbers = [1, 2, 3, 4]
numbers[1:3] = [99]
print(numbers)

# Note: The length of the list will change when the number of items inserted does not match the number of items replaced.

# Insert Items
# To insert a new list item, without replacing any of the existing values, we can use the insert() method.
# The insert() method inserts an item at the specified index:
colors = ["red", "green", "blue"]
colors.insert(2, "orange")
print(colors)

# Note: As a result of the example above, the list will now contain 4 items.
print(len(colors))
