# F-Strings

# F-String was introduced in Python 3.6, and is now the preferred way of formatting strings.
# To specify a string as an f-string, simply put an f in front of the string literal.

msg = f"The ticket costs 15 euros"
print(msg)

# Placeholders and Modifiers

# To format values in an f-string, add placeholders {}, a placeholder can contain
# variables, operations, functions, and modifiers to format the value.

ticket = 15
msg = f"The ticket costs {ticket} euros"
print(msg)

# A placeholder can also include a modifier to format the value.
# A modifier is included by adding a colon : followed by a legal formatting type, like .2f which means fixed point number with 2 decimals:
msg = f"The ticket costs {ticket:.2f} euros"
print(msg)

# You can also format a value directly without keeping it in a variable:
msg = f"The ticket costs {18:.2f} euros"
print(msg)

# Perform Operations in F-Strings

# You can perform Python operations inside the placeholders.
msg = f"Four tickets cost {4 * 15} euros"
print(msg)

price = 15
discount = 0.2
msg = f"After discount: {price - (price * discount)} euros"
print(msg)

# You can also use if...else statements inside the placeholders:
price = 80
msg = f"This is {'Expensive' if price > 50 else 'Cheap'}"
print(msg)

# Execute Functions in F-Strings

# You can execute functions inside the placeholder:
animal = "cats"
msg = f"I love {animal.upper()}"
print(msg)


# The function does not have to be a built-in Python method, you can create your own function.
def feet_to_cm(x):
    return x * 30.48


msg = f"The mountain is {feet_to_cm(1000)} cm high"
print(msg)
