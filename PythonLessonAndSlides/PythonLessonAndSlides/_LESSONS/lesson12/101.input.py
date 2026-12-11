# Converting User Input
# Because input() always returns a string, you must convert the value if you need a number.
# The int() function converts to a whole number, and float() converts to a decimal number.

import math

# Find the square root of the number:
text = input("Enter a number: ")
root = math.sqrt(float(text))
print(f"The square root of {text} is {root}")

# Without the conversion, + joins strings instead of adding numbers
a = input("First number: ")
b = input("Second number: ")
print(a + b)
print(int(a) + int(b))

# Validating User Input
# If the user types something that cannot be converted, the program crashes with a ValueError.
# Wrap the conversion in try...except and ask again, until the input is valid:
asking = True
while asking:
    answer = input("Enter your age: ")
    try:
        age = int(answer)
        asking = False
    except ValueError:
        print("Wrong input, please try again.")

print("Thank you!")
print(f"Next year you will be {age + 1}")

# A common pattern: loop forever, and break when the input is valid
while True:
    answer = input("Enter a number between 1 and 10: ")
    if answer.isdigit() and 1 <= int(answer) <= 10:
        break
    print("That is not between 1 and 10")

print(f"You chose {answer}")

# strip() removes extra spaces, lower() makes the answer easy to compare
reply = input("Continue? (yes/no): ").strip().lower()
if reply == "yes":
    print("Continuing...")
else:
    print("Stopping...")
