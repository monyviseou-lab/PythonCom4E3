# Python has a set of built-in methods that you can use on lists.

# append()    Adds an element at the end of the list
# clear()     Removes all the elements from the list
# copy()      Returns a copy of the list
# count()     Returns the number of elements with the specified value
# extend()    Add the elements of a list (or any iterable), to the end of the current list
# index()     Returns the index of the first element with the specified value
# insert()    Adds an element at the specified position
# pop()       Removes the element at the specified position
# remove()    Removes the first item with the specified value
# reverse()   Reverses the order of the list
# sort()      Sorts the list

nums = [4, 2, 7, 2, 9, 2]

# count() - how many times a value appears
print(nums.count(2))
print(nums.count(5))

# index() - position of the first match
print(nums.index(7))
print(nums.index(2))
print(nums.index(2, 2))     # start searching from position 2

# index() raises an error when the value is missing
# print(nums.index(100))    # ValueError

# Methods that change the list return None
result = nums.append(10)
print(result)
print(nums)

# Built-in functions that work on lists
print(len(nums))
print(min(nums))
print(max(nums))
print(sum(nums))
