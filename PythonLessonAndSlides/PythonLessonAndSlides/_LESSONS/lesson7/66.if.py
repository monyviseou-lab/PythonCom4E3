# Python supports the usual logical conditions from mathematics:

# Equals:                   a == b
# Not Equals:               a != b
# Less than:                a < b
# Less than or equal to:    a <= b
# Greater than:             a > b
# Greater than or equal to: a >= b

# These conditions can be used in several ways, most commonly in "if statements" and loops.

# An "if statement" is written by using the if keyword.
width = 40
height = 90

if height > width:
    print("height is greater than width")

# In this example we use two variables, width and height, which are used as part of the if statement
# to test whether height is greater than width.
# As width is 40, and height is 90, we know that 90 is greater than 40, and so we print to screen that "height is greater than width".

# Check a number
temperature = 15
if temperature > 0:
    print("The temperature is above freezing")

# Indentation
# Python relies on indentation (whitespace at the beginning of a line) to define scope in the code.
# Other programming languages often use curly-brackets for this purpose.
# Spaces or tabs both work, but all statements in the same block need the same amount.

# If statement, without indentation (will raise an error):
# if height > width:
# print("height is greater than width")     # IndentationError

# Multiple statements in one block
age = 22
if age >= 18:
    print("You are an adult")
    print("You can vote")
    print("You have full legal rights")

# Boolean variables can be used directly as conditions
is_logged_in = True
if is_logged_in:
    print("Welcome back!")

# Truthy and falsy values
# These are treated as False: 0, "", None, [], (), {} and set(). Everything else is True.
basket = ["bread", "milk"]
if basket:
    print("The basket is not empty")

name = ""
if not name:
    print("The name is empty")

# Even the string "False" is True, because it is not empty
if "False":
    print("A non-empty string is True")
