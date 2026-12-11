# A function is a block of code which only runs when it is called.
# You can pass data, known as parameters, into a function.
# A function can return data as a result.

# Creating a Function
# In Python a function is defined using the def keyword, followed by a function name, parentheses and a colon.
# The body of the function must be indented.
def say_hello():
    print("Hello from a function")


# Calling a Function
# To call a function, use the function name followed by parentheses.
# You can call the same function as many times as you like.
say_hello()
say_hello()

# Function Names
# - A function name must start with a letter or an underscore
# - It can only contain letters, numbers and underscores
# - Function names are case-sensitive
# - Use descriptive names

# Valid examples:
# calculate_sum()
# _private_function()
# myFunction2()

# Why Use Functions?
# Functions let you reuse code. Define the code once, and use it many times.

# Without functions, the same code is repeated:
km1 = 5
miles1 = km1 * 0.621371
print(miles1)

km2 = 10
miles2 = km2 * 0.621371
print(miles2)

km3 = 42
miles3 = km3 * 0.621371
print(miles3)


# With a function, the code is written once:
def km_to_miles(km):
    return km * 0.621371


print(km_to_miles(5))
print(km_to_miles(10))
print(km_to_miles(42))


# Return Values
# The return statement sends a result back to the caller and ends the function.
# The returned value can be stored in a variable or used directly.
def get_message():
    return "Hello from a function"


message = get_message()
print(message)
print(get_message())


# A function without a return statement returns None
def no_return():
    x = 1 + 1


print(no_return())


# The pass Statement
# Function definitions cannot be empty, but if you for some reason have a function definition with no content,
# put in the pass statement to avoid getting an error.
def todo_later():
    pass
