# Short Hand If
# If you have only one statement to execute, you can put it on the same line as the if statement.
# Note: you still need the colon : after the condition.
a = 9
b = 4
if a > b: print("a is greater than b")

# Short Hand If ... Else
# If you have only one statement to execute, one for if, and one for else, you can put it all on the same line.
# This technique is known as a conditional expression (sometimes called a ternary operator).
a = 3
b = 70
print("A") if a > b else print("B")

# You can also use it to choose a value and assign it to a variable:
# variable = value_if_true if condition else value_if_false
a = 10
b = 25
bigger = a if a > b else b
print("Bigger is", bigger)

# Multiple conditions on one line (a chained conditional expression)
a = 70
b = 70
print("A") if a > b else print("=") if a == b else print("B")

# Practical uses
# Ternary expressions suit simple assignments and return statements.
x = 31
y = 18
max_value = x if x > y else y
print("Maximum value:", max_value)

# Setting a default value
username = ""
display_name = username if username else "Guest"
print("Welcome,", display_name)

# Use it when the condition and the actions are simple.
# Avoid it for complex conditions or multiple lines of code, use a regular if...else instead.
age = 20
status = "adult" if age >= 18 else "minor"
print(status)
