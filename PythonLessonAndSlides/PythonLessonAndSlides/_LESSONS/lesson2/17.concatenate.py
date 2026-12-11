# String Concatenation

# To concatenate, or combine, two strings you can use the + operator.

first = "Good"
second = "Night"

# Merge variable first with variable second into variable third
third = first + second
print(third)

# To add a space between them, add a " "
fourth = first + " " + second
print(fourth)

# You can concatenate more than two strings in one line
print(first + " " + second + "!")

# You cannot concatenate a string and a number directly
age = 25
# print("Age: " + age)    # TypeError: can only concatenate str (not "int") to str

# Convert the number to a string first (see casting)
print("Age: " + str(age))

# Or use string formatting, which is the topic of the next lesson
