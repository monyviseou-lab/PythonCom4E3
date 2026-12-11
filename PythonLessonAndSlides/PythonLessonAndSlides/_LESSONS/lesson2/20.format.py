# String format()

# Before Python 3.6 we used the format() method to format strings.
# The format() method can still be used, but f-strings are faster and the preferred way to format strings.

# The format() method uses {} placeholders, and the values are passed as arguments.
qty = 12
txt = "I bought {} eggs"
print(txt.format(qty))

# You can add parameters inside the curly brackets to specify how to convert the value:
price = 3.5
txt = "The price is {:.2f} dollars"
print(txt.format(price))

# Multiple Values

# If you want to use more values, just add more values to the format() method:
quantity = 6
itemno = 204
price = 2.5
order = "I want {} pieces of item number {} for {:.2f} dollars."
print(order.format(quantity, itemno, price))

# Index Numbers

# You can use index numbers (a number inside the curly brackets {0}) to be sure the values are placed in the correct placeholders:
order = "I want {0} pieces of item number {1} for {2:.2f} dollars."
print(order.format(quantity, itemno, price))

# Also, if you want to refer to the same value more than once, use the index number:
age = 30
name = "Maria"
txt = "Her name is {1}. {1} is {0} years old."
print(txt.format(age, name))

# Named Indexes

# You can also use named indexes by entering a name inside the curly brackets {name},
# but then you must use names when you pass the parameter values.
order = "I have a {brand}, it is a {model}."
print(order.format(brand="Toyota", model="Corolla"))
