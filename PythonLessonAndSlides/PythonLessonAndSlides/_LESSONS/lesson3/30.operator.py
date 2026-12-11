# Logical operators are used to combine conditional statements:

# and   Returns True if both statements are true                    x < 5 and x < 10
# or    Returns True if one of the statements is true               x < 5 or x < 4
# not   Reverse the result, returns False if the result is true     not(x < 5 and x < 10)

x = 7

# and: both conditions must be true
print(x > 0 and x < 10)
print(x > 0 and x < 5)

# or: at least one condition must be true
print(x < 3 or x > 6)
print(x < 3 or x > 9)

# not: reverses the result
print(not(x > 3 and x < 10))
print(not x == 7)

# Combine them with variables that hold Boolean values
has_ticket = True
is_late = False

if has_ticket and not is_late:
    print("Welcome to the show!")
