# Python allows for user input.
# That means we are able to ask the user for input.

# The input() function pauses your program and waits for the user to enter some text.
# Use it by typing in the console window when the program asks.

# Note: input() always returns a string, even if the user types a number.

# Basic input on a new line:
print("Enter your city:")
city = input()
print(f"You live in {city}")

# Input with a prompt
# The input() function can take a prompt, which is displayed before the user types, on the same line:
city = input("Enter your city: ")
print(f"You live in {city}")

# Multiple inputs
# You can call input() as many times as you need:
name = input("Enter your name: ")
print(f"Hello {name}")

pet = input("What is your favorite pet: ")
food = input("What is your favorite food: ")
number = input("What is your lucky number: ")
print(f"Do you want a {pet} that eats {food} {number} times a day?")

# input() always gives a string
print(type(number))
