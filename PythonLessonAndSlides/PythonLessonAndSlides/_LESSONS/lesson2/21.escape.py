# Escape Character

# To insert characters that are illegal in a string, use an escape character.
# An escape character is a backslash \ followed by the character you want to insert.

# An example of an illegal character is a double quote inside a string that is surrounded by double quotes:
# txt = "They call this place "Paradise" Island."    # SyntaxError

# To fix this problem, use the escape character \"
txt = "They call this place \"Paradise\" Island."
print(txt)

# Other escape characters used in Python:

# \'     Single Quote
# \\     Backslash
# \n     New Line
# \r     Carriage Return
# \t     Tab
# \b     Backspace
# \f     Form Feed
# \ooo   Octal value
# \xhh   Hex value

print('It\'s a sunny day')      # single quote
print("C:\\Users\\Guest")       # backslash
print("Line one\nLine two")     # new line
print("Name:\tSam")             # tab
print("Hello\rJ")               # carriage return, the cursor goes back to the start so "J" overwrites "H" in a terminal
print("Helloo\b!")              # backspace, the cursor moves back one place so "!" overwrites the last "o" in a terminal

# Octal and hex values are converted to the matching character
print("\110\145\154\154\157")   # Hello (octal)
print("\x48\x65\x6c\x6c\x6f")   # Hello (hex)

# A raw string (r in front) ignores escape characters
print(r"C:\new_folder\temp")
