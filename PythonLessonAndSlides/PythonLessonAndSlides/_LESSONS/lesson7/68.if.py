# The else keyword catches anything which isn't caught by the preceding conditions.
# The else block runs when the if condition, and any elif conditions, are all False.
p = 120
q = 45

if q > p:
    print("q is greater than p")
elif p == q:
    print("p and q are equal")
else:
    print("p is greater than q")

# In this example p is greater than q, so the first condition is not true, also the elif condition is not true,
# so we go to the else condition and print to screen that "p is greater than q".

# You can also have an else without the elif:
if q > p:
    print("q is greater than p")
else:
    print("q is not greater than p")

# Note: else must be the last branch. An elif cannot come after an else.

# Even or odd
number = 12

if number % 2 == 0:
    print("The number is even")
else:
    print("The number is odd")

# Temperature classifier
temperature = 8

if temperature > 30:
    print("It's hot outside!")
elif temperature > 20:
    print("It's warm outside")
elif temperature > 10:
    print("It's cool outside")
else:
    print("It's cold outside!")

# Validation: use else as a fallback
username = ""

if len(username) > 0:
    print(f"Welcome, {username}!")
else:
    print("Error: Username cannot be empty")
