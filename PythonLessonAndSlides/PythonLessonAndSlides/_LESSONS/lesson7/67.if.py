# The elif keyword is Python's way of saying "if the previous conditions were not true, then try this condition".
# elif lets you check several expressions and run the block for the first one that is True.
x = 14
y = 14

if y > x:
    print("y is greater than x")
elif x == y:
    print("x and y are equal")

# In this example x is equal to y, so the first condition is not true, but the elif condition is true, so we print to screen that "x and y are equal".

# Multiple elif Statements
# You can have as many elif statements as you need.
# Python checks each condition in order and runs the first one that is true.
mark = 83

if mark >= 90:
    print("Grade: A")
elif mark >= 80:
    print("Grade: B")
elif mark >= 70:
    print("Grade: C")
elif mark >= 60:
    print("Grade: D")

# How elif Works
# Python evaluates the conditions from top to bottom. As soon as it finds a true condition, it runs that block and skips the rest.
# Only the first true condition runs, even if several of them are true:
age = 40

if age < 13:
    print("You are a child")
elif age < 20:
    print("You are a teenager")
elif age < 65:
    print("You are an adult")
elif age >= 40:
    print("This line is never reached, even though age >= 40 is true")

# When to use elif
# Use elif for conditions that exclude each other. It is also more efficient than separate if statements,
# because Python stops checking once it finds a true condition.
month = 3

if month == 1:
    print("January")
elif month == 2:
    print("February")
elif month == 3:
    print("March")
elif month == 4:
    print("April")

# Separate if statements are ALL checked, even after one is true
n = 10
if n > 5:
    print("greater than 5")
if n > 8:
    print("greater than 8")
