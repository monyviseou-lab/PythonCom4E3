# The range() Function
# To loop through a set of code a specified number of times, we can use the range() function.
# The range() function returns a sequence of numbers, starting from 0 by default, and increments by 1 (by default), and ends at a specified number.
for n in range(5):
    print(n)

# Note that range(5) is not the values of 0 to 5, but the values 0 to 4.

# The range() function defaults to 0 as a starting value, however it is possible to specify the starting value by adding a parameter: range(3, 7), which means values from 3 to 7 (but not including 7):
for n in range(3, 7):
    print(n)

# The range() function defaults to increment the sequence by 1, however it is possible to specify the increment value by adding a third parameter: range(3, 30, 5):
for n in range(3, 30, 5):
    print(n)

# Count backwards with a negative step
for n in range(5, 0, -1):
    print(n)

# Else in For Loop
# The else keyword in a for loop specifies a block of code to be executed when the loop is finished:
# Print all numbers from 0 to 4, and print a message when the loop has ended:
for n in range(5):
    print(n)
else:
    print("Finally finished!")

# Note: The else block will NOT be executed if the loop is stopped by a break statement.
for n in range(5):
    if n == 2:
        break
    print(n)
else:
    print("Finally finished!")

# Nested Loops
# A nested loop is a loop inside a loop.
# The "inner loop" will be executed one time for each iteration of the "outer loop":
# Print each size for each color:
sizes = ["small", "medium", "large"]
colors = ["red", "blue"]

for size in sizes:
    for color in colors:
        print(size, color)

# A multiplication table with nested loops
for row in range(1, 4):
    for col in range(1, 4):
        print(row * col, end=" ")
    print()

# The pass Statement
# for loops cannot be empty, but if you for some reason have a for loop with no content,
# put in the pass statement to avoid getting an error.
for n in [0, 1, 2]:
    pass
