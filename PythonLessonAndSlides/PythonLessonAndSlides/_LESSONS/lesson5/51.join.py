# Join Two Tuples
# To join two or more tuples you can use the + operator:
tuple1 = ("x", "y", "z")
tuple2 = (7, 8, 9)

tuple3 = tuple1 + tuple2
print(tuple3)

# Multiply Tuples
# If you want to multiply the content of a tuple a given number of times, you can use the * operator:
metals = ("gold", "silver", "bronze")
repeated = metals * 3

print(repeated)

# Tuple Methods
# Python has two built-in methods that you can use on tuples.

# count()   Returns the number of times a specified value occurs in a tuple
# index()   Searches the tuple for a specified value and returns the position of where it was found

numbers = (5, 3, 5, 8, 5, 1)

print(numbers.count(5))
print(numbers.index(8))

# Built-in functions that work on tuples
print(len(numbers))
print(min(numbers))
print(max(numbers))
print(sum(numbers))
print(sorted(numbers))      # sorted() returns a list
