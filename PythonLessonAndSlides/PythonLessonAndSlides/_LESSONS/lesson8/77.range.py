# The range() function is a built-in function that returns a sequence of numbers.
# It is most often used to loop a set number of times, and its type is range.

# A range is immutable, it cannot be changed after it is created.

# range() takes 1, 2 or 3 arguments: range(start, stop, step)

# One argument - the stop value. The start value defaults to 0, and the stop value is NOT included.
a = range(8)        # 0, 1, 2, 3, 4, 5, 6, 7

# Two arguments - start and stop
b = range(4, 9)     # 4, 5, 6, 7, 8

# Three arguments - start, stop and step (the difference between the numbers, 1 by default)
c = range(4, 20, 4)     # 4, 8, 12, 16

print(type(a))
print(a)

# A range cannot be displayed directly, convert it with list():
print(list(a))
print(list(b))
print(list(c))

# More examples
print(list(range(1, 6)))
print(list(range(10, 0, -2)))
print(list(range(0)))       # an empty range

# Slicing a range
r = range(10)
print(r[3])
print(r[:4])

# Membership - is a value in the range?
r = range(0, 20, 5)
print(10 in r)
print(11 in r)

# Length
print(len(r))

# Looping
for i in range(3):
    print("Round", i)

# Sum of numbers from 1 to 100
print(sum(range(1, 101)))
