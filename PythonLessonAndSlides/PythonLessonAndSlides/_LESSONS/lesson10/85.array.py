# Note: Python does not have built-in support for Arrays, but Python Lists can be used instead.

# Arrays are used to store multiple values in one single variable.
# Instead of three separate variables:
bike1 = "Trek"
bike2 = "Giant"
bike3 = "Specialized"

# you can keep them together in one list (used as an array):
bikes = ["Trek", "Giant", "Specialized"]
print(bikes)

# An array can hold many values under a single name, and you can access the values by referring to an index number.

# Access the Elements of an Array
# You refer to an array element by referring to the index number. Indexing starts at 0.
first = bikes[0]
print(first)

# Modify the Value of an Array Element
bikes[0] = "Cannondale"
print(bikes)

# The Length of an Array
# Use the len() method to return the length of an array (the number of elements in an array).
# Note: The length of an array is always one more than the highest array index.
print(len(bikes))

# Looping Array Elements
# You can use the for in loop to loop through all the elements of an array.
for bike in bikes:
    print(bike)

# Adding Array Elements
# You can use the append() method to add an element to an array.
bikes.append("Scott")
print(bikes)

# Removing Array Elements
# You can use the pop() method to remove an element from the array, by position.
bikes.pop(1)
print(bikes)

# You can also use the remove() method to remove an element from the array, by value.
# Note: The remove() method removes only the first occurrence of the specified value.
bikes.remove("Scott")
print(bikes)

# Array Methods
# Python has a set of built-in methods that you can use on lists/arrays.
# append(), clear(), copy(), count(), extend(), index(), insert(), pop(), remove(), reverse(), sort()

# For real arrays, where every element has the same type, use the built-in array module
# (or the NumPy library for scientific work):
from array import array

numbers = array("i", [3, 1, 4, 1, 5])    # "i" means signed integers
numbers.append(9)
print(numbers)
print(numbers[2])
print(len(numbers))

# An array only accepts its own type
# numbers.append("text")      # TypeError
