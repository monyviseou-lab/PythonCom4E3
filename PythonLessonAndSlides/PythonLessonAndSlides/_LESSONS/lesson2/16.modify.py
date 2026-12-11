# Python has a set of built-in methods that you can use on strings.

# Note: all string methods return new values. They do not change the original string.

msg = "Learning Python is Fun"

# Upper Case
print(msg.upper())

# Lower Case
print(msg.lower())

# Remove Whitespace

# Whitespace is the space before and/or after the actual text, and very often you want to remove this space.
padded = "   Learning Python   "
print(padded.strip())
print(padded.lstrip())    # only the left side
print(padded.rstrip())    # only the right side

# Replace String
print(msg.replace("Fun", "Easy"))
print(msg.replace("n", "N"))

# Split String

# The split() method returns a list where the text between the specified separator becomes the list items.
print(msg.split(" "))

csv_line = "red,green,blue"
print(csv_line.split(","))

# The original string is unchanged
print(msg)
