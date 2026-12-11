# Access Items

# List items are indexed and you can access them by referring to the index number.
# Remember: the first item has index 0.
planets = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus"]

print(planets[0])
print(planets[3])

# Negative Indexing
# Negative indexing means start from the end. -1 refers to the last item, -2 refers to the second last item etc.
print(planets[-1])
print(planets[-2])

# Range of Indexes
# You can specify a range of indexes by specifying where to start and where to end the range.
# The return value is a new list with the specified items.
# The start is included, the end is NOT included.
print(planets[1:4])

# By leaving out the start value, the range will start at the first item:
print(planets[:3])

# By leaving out the end value, the range will go on to the end of the list:
print(planets[4:])

# Range of Negative Indexes
# Specify negative indexes if you want to start the search from the end of the list:
print(planets[-3:-1])

# You can also add a step to the range
print(planets[::2])
print(planets[::-1])    # reversed

# Check if Item Exists
# To determine if a specified item is present in a list use the in keyword:
if "Earth" in planets:
    print("Yes, 'Earth' is in the planets list")

# Accessing an index that does not exist is an error
# print(planets[10])    # IndexError: list index out of range

# index() returns the position of an item
print(planets.index("Mars"))
