# Nested If
# You can have if statements inside if statements, this is called nested if statements.
# The inner condition is only checked when the outer condition is true.
x = 52

if x > 10:
    print("Above ten,")
    if x > 20:
        print("and also above 20!")
    else:
        print("but not above 20.")

# Nested if in practice
age = 30
has_license = True

if age >= 18:
    if has_license:
        print("You can drive")
    else:
        print("You need a license")
else:
    print("You are too young to drive")

# Multiple levels
# You can nest as many levels as you need, but too many levels make the code hard to read.
score = 70
attendance = 95
submitted = False

if score >= 60:
    if attendance >= 80:
        if submitted:
            print("Pass with good standing")
        else:
            print("Pass but missing assignment")
    else:
        print("Pass but low attendance")
else:
    print("Fail")

# Nested if vs logical operators
# When both conditions are simple and equally important, a nested if can be written with "and":
temperature = 30
is_sunny = True

if temperature > 20:
    if is_sunny:
        print("Perfect beach weather!")

# is the same as
if temperature > 20 and is_sunny:
    print("Perfect beach weather!")

# Keep the nested form when the inner logic is complex or depends on the outer condition.

# Login validation with nested checks
username = "Sam"
password = "abc123"
is_active = False

if username:
    if password:
        if is_active:
            print("Login successful")
        else:
            print("Account is not active")
    else:
        print("Password required")
else:
    print("Username required")

# Nested if mixed with elif
mark = 95
bonus = 3

if mark >= 90:
    if bonus > 0:
        print("A+ grade")
    else:
        print("A grade")
elif mark >= 80:
    print("B grade")
else:
    print("C grade or below")
