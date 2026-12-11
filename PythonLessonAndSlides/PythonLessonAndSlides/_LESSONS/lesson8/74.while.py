# Python has two primitive loop commands:
# while loops
# for loops

# The while Loop
# With the while loop we can execute a set of statements as long as a condition is true.
# Print i as long as i is less than 5:
i = 1
while i < 5:
    print(i)
    i += 1

# Note: remember to increment i, or else the loop will continue forever.
# The while loop requires relevant variables to be ready, in this example we need to define an indexing variable, i, which we set to 1.

# The break Statement
# With the break statement we can stop the loop even if the while condition is true:
# Exit the loop when i is 4:
i = 1
while i < 8:
    print(i)
    if i == 4:
        break
    i += 1

# The continue Statement
# With the continue statement we can stop the current iteration, and continue with the next:
# Continue to the next iteration if i is 4:
i = 0
while i < 8:
    i += 1
    if i == 4:
        continue
    print(i)

# The else Statement
# With the else statement we can run a block of code once when the condition no longer is true:
i = 1
while i < 4:
    print(i)
    i += 1
else:
    print("i is no longer less than 4")

# The else block does NOT run if the loop is stopped by break
i = 1
while i < 4:
    if i == 2:
        break
    print(i)
    i += 1
else:
    print("This is never printed")

# Count down
countdown = 3
while countdown > 0:
    print(countdown)
    countdown -= 1
print("Liftoff!")
