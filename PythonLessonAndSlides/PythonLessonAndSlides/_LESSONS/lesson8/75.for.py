# A for loop is used for iterating over a sequence (that is either a list, a tuple, a dictionary, a set, or a string).

# This is less like the for keyword in other programming languages, and works more like an iterator method as found in other object-orientated programming languages.

# With the for loop we can execute a set of statements, once for each item in a list, tuple, set etc.
# Print each color in a colors list:
colors = ["red", "green", "blue"]
for color in colors:
    print(color)

# The for loop does not require an indexing variable to set beforehand.

# Looping Through a String
# Even strings are iterable objects, they contain a sequence of characters:
for letter in "apple":
    print(letter)

# The break Statement
# With the break statement we can stop the loop before it has looped through all the items:
# Exit the loop when color is "green":
for color in colors:
    print(color)
    if color == "green":
        break

# Exit the loop when color is "green", but this time the break comes before the print:
for color in colors:
    if color == "green":
        break
    print(color)

# The continue Statement
# With the continue statement we can stop the current iteration of the loop, and continue with the next:
# Do not print green:
for color in colors:
    if color == "green":
        continue
    print(color)

# Loop through a dictionary and a tuple
prices = {"tea": 2, "coffee": 3}
for item in prices:
    print(item, prices[item])

for number in (10, 20, 30):
    print(number)

# Loop with the position of each item
for index, color in enumerate(colors, start=1):
    print(index, color)
