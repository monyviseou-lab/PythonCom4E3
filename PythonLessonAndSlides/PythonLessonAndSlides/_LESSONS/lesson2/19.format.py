# More Modifiers

# Use a comma as a thousand separator
salary = 4500000
print(f"The salary is {salary:,} dollars")

# or an underscore
print(f"The salary is {salary:_} dollars")

# Formatting Types
# Here are some common formatting types you can use after the colon:

# :<    Left aligns the result (within the available space)
# :>    Right aligns the result (within the available space)
# :^    Center aligns the result (within the available space)
# :+    Use a sign to indicate if the result is positive or negative
# :,    Use a comma as a thousand separator
# :_    Use an underscore as a thousand separator
# :b    Binary format
# :d    Decimal format
# :e    Scientific format, with a lower case e
# :E    Scientific format, with an upper case E
# :f    Fix point number format
# :o    Octal format
# :x    Hex format, lower case
# :X    Hex format, upper case
# :%    Percentage format

n = 255

print(f"{n:b}")      # binary
print(f"{n:o}")      # octal
print(f"{n:x}")      # hex, lower case
print(f"{n:X}")      # hex, upper case
print(f"{n:e}")      # scientific
print(f"{n:+}")      # with sign
print(f"{0.256:%}")  # percentage
print(f"{0.256:.1%}")

# Alignment inside a width of 10 characters. The | marks show the edges.
name = "Sam"
print(f"|{name:<10}|")
print(f"|{name:>10}|")
print(f"|{name:^10}|")
print(f"|{name:*^10}|")   # fill the empty space with *
