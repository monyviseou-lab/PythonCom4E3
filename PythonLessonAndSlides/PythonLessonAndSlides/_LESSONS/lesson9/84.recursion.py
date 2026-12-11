# Recursion is when a function calls itself.
# It is a way of looping through data to reach a result.

# The developer should be very careful with recursion, as it can be quite easy to slip into writing a function which never terminates,
# or one that uses excess amounts of memory or processor power.
# However, when written correctly recursion can be a very efficient and mathematically-elegant approach to programming.

# Every recursive function needs two parts:
# 1. A base case, which stops the recursion
# 2. A recursive case, where the function calls itself with a changed argument
# Without a base case, the function calls itself forever and Python raises a RecursionError.


# Countdown
def countdown(n):
    if n <= 0:
        print("Done!")        # base case
    else:
        print(n)
        countdown(n - 1)      # recursive case


countdown(4)


# Factorial: 5! = 5 * 4 * 3 * 2 * 1
def factorial(n):
    if n == 0 or n == 1:
        return 1              # base case
    return n * factorial(n - 1)


print(factorial(5))
print(factorial(6))


# Fibonacci: each number is the sum of the two numbers before it: 0, 1, 1, 2, 3, 5, 8, 13 ...
def fibonacci(n):
    if n <= 1:
        return n              # base case
    return fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(8))
print([fibonacci(i) for i in range(10)])


# Recursion with lists
# Sum of a list: the first item plus the sum of the rest
def sum_list(numbers):
    if len(numbers) == 0:
        return 0              # base case
    return numbers[0] + sum_list(numbers[1:])


print(sum_list([2, 4, 6, 8]))


# Maximum of a list: compare the first item with the maximum of the rest
def max_list(numbers):
    if len(numbers) == 1:
        return numbers[0]     # base case
    rest_max = max_list(numbers[1:])
    return numbers[0] if numbers[0] > rest_max else rest_max


print(max_list([5, 12, 3, 9, 7]))


# Reverse a string recursively
def reverse_text(text):
    if len(text) <= 1:
        return text
    return reverse_text(text[1:]) + text[0]


print(reverse_text("python"))

# Recursion Depth Limit
# Python limits how deep recursion can go, usually to around 1000 calls.
import sys

print(sys.getrecursionlimit())

# You can raise it with sys.setrecursionlimit(), but be careful, a very high limit can crash the program.
# For very deep recursion, use a loop (iteration) instead.


def forever(n):
    return forever(n + 1)       # no base case!


try:
    forever(0)
except RecursionError:
    print("RecursionError: maximum recursion depth exceeded")
