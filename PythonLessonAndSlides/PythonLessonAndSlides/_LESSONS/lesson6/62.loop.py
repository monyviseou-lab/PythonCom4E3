# Loop Through a Dictionary
# You can loop through a dictionary by using a for loop.
# When looping through a dictionary, the return value are the keys of the dictionary, but there are methods to return the values as well.
student = {
    "name": "Liam",
    "grade": 10,
    "city": "Dublin"
}

# Print all key names in the dictionary, one by one:
for key in student:
    print(key)

# Print all values in the dictionary, one by one:
for key in student:
    print(student[key])

# You can also use the values() method to return values of a dictionary:
for value in student.values():
    print(value)

# You can use the keys() method to return the keys of a dictionary:
for key in student.keys():
    print(key)

# Loop through both keys and values, by using the items() method:
for key, value in student.items():
    print(key, value)

# Use f-strings to print the pairs nicely
for key, value in student.items():
    print(f"{key} -> {value}")

# Dictionary comprehension, like list comprehension, builds a new dictionary
squares = {n: n ** 2 for n in range(1, 6)}
print(squares)
