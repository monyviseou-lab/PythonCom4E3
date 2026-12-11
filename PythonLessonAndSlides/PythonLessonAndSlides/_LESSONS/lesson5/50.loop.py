# Loop Through a Tuple
# You can loop through the tuple items by using a for loop.
metals = ("gold", "silver", "bronze")

for metal in metals:
    print(metal)

# Loop Through the Index Numbers
# You can also loop through the tuple items by referring to their index number.
# Use the range() and len() functions to create a suitable iterable.
for i in range(len(metals)):
    print(i, metals[i])

# Using a While Loop
# You can loop through the tuple items by using a while loop.
# Use the len() function to determine the length of the tuple, then start at 0 and loop your way through the tuple items by referring to their indexes.
# Remember to increase the index by 1 after each iteration.
i = 0
while i < len(metals):
    print(metals[i])
    i = i + 1

# Unpack each item when the tuple holds smaller tuples
points = ((1, 2), (3, 4), (5, 6))

for x, y in points:
    print(x, y)
