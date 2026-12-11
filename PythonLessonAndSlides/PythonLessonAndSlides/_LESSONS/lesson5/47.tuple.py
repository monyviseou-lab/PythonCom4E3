# Access Tuple Items
# You can access tuple items by referring to the index number, inside square brackets.
# Remember: the first item has index 0.
weekdays = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")

print(weekdays[0])
print(weekdays[4])

# Negative Indexing
# Negative indexing means start from the end. -1 refers to the last item, -2 refers to the second last item etc.
print(weekdays[-1])
print(weekdays[-3])

# Range of Indexes
# You can specify a range of indexes by specifying where to start and where to end the range.
# When specifying a range, the return value will be a new tuple with the specified items.
# The start is included, the end is NOT included.
print(weekdays[1:4])

# By leaving out the start value, the range will start at the first item:
print(weekdays[:3])

# By leaving out the end value, the range will go on to the end of the tuple:
print(weekdays[5:])

# Range of Negative Indexes
print(weekdays[-4:-1])

# Check if Item Exists
# To determine if a specified item is present in a tuple use the in keyword:
if "Fri" in weekdays:
    print("Yes, 'Fri' is in the weekdays tuple")

# count() and index() work on tuples too
print(weekdays.index("Wed"))
print(weekdays.count("Wed"))
