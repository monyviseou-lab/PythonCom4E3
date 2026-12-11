# Logical operators are used to combine conditional statements.
# Python has three of them: and, or, not

# and - the whole condition is true only when BOTH conditions are true
a = 150
b = 20
c = 400

if a > b and c > a:
    print("Both conditions are True")

# or - the whole condition is true when AT LEAST ONE condition is true
if a > b or a > c:
    print("At least one of the conditions is True")

# not - reverses the result of a condition
a = 15
b = 200

if not a > b:
    print("a is NOT greater than b")

# Combining and, or, not
# Python evaluates not first, then and, then or.
age = 30
is_student = False
has_discount_code = True

if (age < 18 or age > 65) and not is_student or has_discount_code:
    print("Discount applies!")

# Use parentheses to make the order clear, and to control it
temperature = 28
is_raining = False
is_weekend = True

if (temperature > 20 and not is_raining) or is_weekend:
    print("Great day for outdoor activities!")

# Truth tables
# and: True only if both are True
print(True and True)
print(True and False)
print(False and False)

# or: False only if both are False
print(True or False)
print(False or False)

# User authentication check
username = "Sara"
password = "pass456"
is_verified = True

if username and password and is_verified:
    print("Login successful")
else:
    print("Login failed")

# Range check
score = 105

if score >= 0 and score <= 100:
    print("Valid score")
else:
    print("Invalid score")
