# Strings in Python are surrounded by either single quotation marks, or double quotation marks.

# 'hello' is the same as "hello"

print("Good morning")
print('Good morning')

# You can use quotes inside a string, as long as they don't match the quotes surrounding the string:
print("That's great")
print("She is called 'Anna'")
print('She is called "Anna"')

# Assigning a string to a variable is done with the variable name followed by an equal sign and the string:
greeting = "Good evening"
print(greeting)

# Multiline strings

# You can assign a multiline string to a variable by using three quotes (""" or ''').
poem = """Roses are red,
violets are blue,
Python is fun,
and so are you."""
print(poem)

# or three single quotes:
poem2 = '''Roses are red,
violets are blue,
Python is fun,
and so are you.'''
print(poem2)

# Note: the line breaks are inserted at the same position as in the code.
