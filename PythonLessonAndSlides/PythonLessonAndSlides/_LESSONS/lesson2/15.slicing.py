# Slicing

# You can return a range of characters by using the slice syntax.
# Specify the start index and the end index, separated by a colon, to return a part of the string.

# Remember: the first character has index 0, and the end index is NOT included.

text = "Programming"
#       01234567890   <- index of each character

# Slice from position 3 to position 7 (not included)
print(text[3:7])

# Slice from the start

# By leaving out the start index, the range will start at the first character:
print(text[:4])

# Slice to the end

# By leaving out the end index, the range will go to the end:
print(text[6:])

# Negative indexing

# Use negative indexes to start the slice from the end of the string:
print(text[-4:-1])

# Slice the whole string, or take every second character with a step
print(text[:])
print(text[::2])
print(text[::-1])   # reversed
