# A lambda function is a small anonymous function.
# A lambda function can take any number of arguments, but can only have one expression.
# The expression is executed and its result is returned.
# Use lambda functions when an anonymous function is required for a short period of time.

# Syntax:
# lambda arguments : expression

# Add 15 to argument a, and return the result:
add_fifteen = lambda a: a + 15
print(add_fifteen(5))

# Lambda functions can take any number of arguments:
# Multiply argument a with argument b and return the result:
multiply = lambda a, b: a * b
print(multiply(4, 7))

# Summarize arguments a, b, and c and return the result:
add_three = lambda a, b, c: a + b + c
print(add_three(5, 6, 2))

# It is the same as a normal function
def multiply_def(a, b):
    return a * b


print(multiply_def(4, 7))

# Why Use Lambda Functions?
# The power of lambda is better shown when you use them as an anonymous function inside another function.
# Say you have a function definition that takes one argument, and that argument will be multiplied with an unknown number:
def make_multiplier(n):
    return lambda a: a * n


doubler = make_multiplier(2)
tripler = make_multiplier(3)

print(doubler(11))
print(tripler(11))

# Lambda with map()
# map() applies a function to every item in an iterable:
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))
print(squared)

# Lambda with filter()
# filter() keeps only the items for which the function returns True:
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)

# Lambda with sorted()
# Lambda functions are often used as the sort key:
students = [("Ann", 21), ("Bob", 19), ("Cid", 25)]
by_age = sorted(students, key=lambda s: s[1])
print(by_age)

words = ["kiwi", "fig", "banana", "plum"]
by_length = sorted(words, key=lambda w: len(w))
print(by_length)
