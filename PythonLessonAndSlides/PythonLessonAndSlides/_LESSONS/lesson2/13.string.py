# Strings are arrays

# Like many other popular programming languages, strings in Python are arrays of unicode characters.
# However, Python does not have a character data type, a single character is simply a string with a length of 1.

# Square brackets can be used to access elements of the string.
# The first character has index 0.

word = "Python rocks!"
print(word[0])
print(word[1])
print(word[-1])     # negative index counts from the end

# Looping through a string

# Since strings are arrays, we can loop through the characters in a string with a for loop.
for letter in "mango":
    print(letter)

# String length

# To get the length of a string, use the len() function.
print(len(word))
print(len("mango"))
print(len(""))
