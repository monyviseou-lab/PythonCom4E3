# The pass Statement
# if statements cannot be empty, but if you for some reason have an if statement with no content,
# put in the pass statement to avoid getting an error.
# pass is a null operation: nothing happens when it executes. It works as a placeholder.
a = 12
b = 99

if b > a:
    pass

# Why use pass?
# - To sketch the structure of a program before writing the logic
# - When a statement is required by the syntax, but you do not want any action
# - As a placeholder for future code
# - In empty functions or classes you plan to write later

# pass during development
age = 16

if age < 18:
    pass    # TODO: add underage logic later
else:
    print("Access granted")

# pass vs comments
# Python ignores comments, but pass is a real statement that runs (and does nothing).
# Python needs a statement where a block is expected, so a comment alone is not enough:

# score = 85
# if score > 90:
#     # This is excellent
# print("done")        # IndentationError: expected an indented block

# Fixed with pass
score = 85

if score > 90:
    pass    # This is excellent
print("Score processed")

# pass in an elif branch
value = 0

if value < 0:
    print("Negative value")
elif value == 0:
    pass    # Zero case - no action needed
else:
    print("Positive value")


# pass is also common in functions and classes
def calculate_discount(price):
    pass    # TODO: implement the discount logic


class Empty:
    pass
