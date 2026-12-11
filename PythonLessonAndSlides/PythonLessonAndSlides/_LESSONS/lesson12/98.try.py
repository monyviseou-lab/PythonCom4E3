# Raise an exception
# As a Python developer you can choose to throw an exception if a condition occurs.
# To throw (or raise) an exception, use the raise keyword.

# Raise an error and stop the program if a number is lower than zero:
number = -5

try:
    if number < 0:
        raise Exception("Sorry, no numbers below zero")
except Exception as e:
    print("Caught:", e)

# The raise keyword is used to raise an exception.
# You can define what kind of error to raise, and the text to print to the user.

# Raise a TypeError if the variable is not an integer:
value = "hello"

try:
    if not type(value) is int:
        raise TypeError("Only integers are allowed")
except TypeError as e:
    print("Caught:", e)


# Raise inside a function, and handle it where the function is called
def set_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    return age


try:
    set_age(-3)
except ValueError as e:
    print("Caught:", e)


# Create your own exception
# Make a new class that inherits from Exception (classes are explained in a later lesson):
class TooYoungError(Exception):
    pass


def vote(age):
    if age < 18:
        raise TooYoungError("You must be 18 or older to vote")
    return "You can vote"


try:
    print(vote(20))
    print(vote(15))
except TooYoungError as e:
    print("Caught:", e)

# Re-raise: catch an error, do something, then raise it again
try:
    try:
        10 / 0
    except ZeroDivisionError:
        print("Logging the error...")
        raise
except ZeroDivisionError:
    print("The error was raised again")

# An exception that is not handled stops the program
# raise Exception("This stops the program")
