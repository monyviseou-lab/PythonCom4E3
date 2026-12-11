# Python has a set of built-in math functions, including an extensive math module, that allows you to perform mathematical tasks on numbers.

# Built-in Math Functions
# The min() and max() functions can be used to find the lowest or highest value in an iterable:
low = min(12, 4, 30)
high = max(12, 4, 30)

print(low)
print(high)

# They also work on a list
scores = [72, 95, 58, 81]
print(min(scores))
print(max(scores))

# The abs() function returns the absolute (positive) value of the specified number:
print(abs(-12.5))

# The pow(x, y) function returns the value of x to the power of y (x^y).
# Return the value of 2 to the power of 5 (same as 2 * 2 * 2 * 2 * 2):
print(pow(2, 5))
print(2 ** 5)

# The round() function rounds a number to the given number of decimals
print(round(3.14159, 2))
print(round(7.5))
print(round(8.5))       # Python rounds .5 to the nearest EVEN number

# sum() adds up all the items of an iterable
print(sum(scores))

# The Math Module
# Python has also a built-in module called math, which extends the list of mathematical functions.
# To use it, you must import the math module:
import math

# When you have imported the math module, you can start using methods and constants of the module.

# The math.sqrt() method for example, returns the square root of a number:
print(math.sqrt(144))

# The math.ceil() method rounds a number upwards to its nearest integer,
# and the math.floor() method rounds a number downwards to its nearest integer, and returns the result:
print(math.ceil(2.1))       # returns 3
print(math.floor(2.9))      # returns 2

# The math.pi constant, returns the value of PI (3.14159...):
print(math.pi)

# More from the math module
print(math.e)               # Euler's number
print(math.factorial(5))    # 5 * 4 * 3 * 2 * 1
print(math.gcd(12, 18))     # greatest common divisor
print(math.trunc(-4.7))     # cuts off the decimals
print(math.sin(math.pi / 2))
print(math.log(100, 10))
