# Loop Through a List
# You can loop through the list items by using a for loop:
animals = ["lion", "zebra", "giraffe"]

for animal in animals:
    print(animal)

# Loop Through the Index Numbers
# You can also loop through the list items by referring to their index number.
# Use the range() and len() functions to create a suitable iterable.
# The iterable created in the example below will be [0, 1, 2]:
for i in range(len(animals)):
    print(i, animals[i])

# enumerate() gives you the index and the item at the same time
for i, animal in enumerate(animals):
    print(i, animal)

# Using a While Loop
# You can loop through the list items by using a while loop.
# Use the len() function to determine the length of the list, then start at 0 and loop your way through the list items by referring to their indexes.
# Remember to increase the index by 1 after each iteration.
i = 0
while i < len(animals):
    print(animals[i])
    i = i + 1

# Looping Using List Comprehension
# List Comprehension offers the shortest syntax for looping through lists:
[print(animal) for animal in animals]
