# Sort List Alphanumerically
# List objects have a sort() method that will sort the list alphanumerically, ascending, by default:
cities = ["Oslo", "Madrid", "Lima", "Rome", "Berlin"]
cities.sort()
print(cities)

# Sort the list numerically:
scores = [88, 45, 71, 90, 12]
scores.sort()
print(scores)

# Sort Descending
# To sort descending, use the keyword argument reverse = True:
cities = ["Oslo", "Madrid", "Lima", "Rome", "Berlin"]
cities.sort(reverse=True)
print(cities)

scores = [88, 45, 71, 90, 12]
scores.sort(reverse=True)
print(scores)

# Customize Sort Function
# You can also customize your own function by using the keyword argument key = function.
# The function will return a number that will be used to sort the list (the lowest number first):
# Sort the list based on how close the number is to 70:
def distance_from_70(n):
    return abs(n - 70)


scores = [88, 45, 71, 90, 12]
scores.sort(key=distance_from_70)
print(scores)

# Sort by the length of each word
cities = ["Oslo", "Madrid", "Lima", "Rome", "Berlin"]
cities.sort(key=len)
print(cities)

# Case Sensitive Sorting
# By default the sort() method is case sensitive, resulting in all capital letters being sorted before lower case letters:
names = ["bob", "Alice", "carol", "Dave"]
names.sort()
print(names)

# Case Insensitive Sort
# Luckily we can use built-in functions as key functions when sorting a list.
# So if you want a case-insensitive sort function, use str.lower as a key function:
names = ["bob", "Alice", "carol", "Dave"]
names.sort(key=str.lower)
print(names)

# Reverse Order
# What if you want to reverse the order of a list, regardless of the alphabet?
# The reverse() method reverses the current sorting order of the elements.
names = ["bob", "Alice", "carol", "Dave"]
names.reverse()
print(names)

# sort() changes the list itself, sorted() returns a new list and leaves the original alone
original = [3, 1, 2]
new_list = sorted(original)
print(original)
print(new_list)
