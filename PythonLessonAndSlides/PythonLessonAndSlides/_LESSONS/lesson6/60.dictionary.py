# Change Values
# You can change the value of a specific item by referring to its key name:
car = {
    "brand": "Toyota",
    "model": "Corolla",
    "year": 2010
}
car["year"] = 2018
print(car)

# Update Dictionary
# The update() method will update the dictionary with the items from the given argument.
# The argument must be a dictionary, or an iterable object with key:value pairs.
car.update({"year": 2022})
print(car)

# update() can change several items at once
car.update({"year": 2023, "model": "Camry"})
print(car)

# Adding Items
# Adding an item to the dictionary is done by using a new index key and assigning a value to it:
car["color"] = "silver"
print(car)

# Update Dictionary
# The update() method will update the dictionary with the items from a given argument.
# If the item does not exist, the item will be added.
car.update({"doors": 4})
print(car)

# update() also accepts a list of pairs, or keyword arguments
car.update([("seats", 5), ("fuel", "petrol")])
car.update(abs=True)
print(car)
