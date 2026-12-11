# There may be times when you want to specify a type on to a variable.
# This can be done with casting.

# Python is an object-oriented language, and as such it uses classes to define data types.
# Casting in Python is therefore done using constructor functions:

# int()   - constructs an integer number from an integer literal,
#           a float literal (by removing all decimals),
#           or a string literal (providing the string represents a whole number)
# float() - constructs a float number from an integer literal, a float literal
#           or a string literal (providing the string represents a float or an integer)
# str()   - constructs a string from a wide variety of data types,
#           including strings, integer literals and float literals

# Integers
a = int(10)         # a will be 10
b = int(6.99)       # b will be 6
c = int("25")       # c will be 25

print(a, b, c)

# Floats
d = float(10)       # d will be 10.0
e = float(6.99)     # e will be 6.99
f = float("25")     # f will be 25.0
g = float("1.75")   # g will be 1.75

print(d, e, f, g)

# Strings
h = str("abc")      # h will be 'abc'
i = str(10)         # i will be '10'
j = str(6.0)        # j will be '6.0'

print(h, i, j)

# Casting is useful because "+" behaves differently for numbers and strings.
age = 20
print("I am " + str(age) + " years old")
print(int("5") + int("6"))
