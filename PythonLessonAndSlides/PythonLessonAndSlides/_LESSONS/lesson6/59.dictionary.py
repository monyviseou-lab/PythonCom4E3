# Accessing Items
# You can access the items of a dictionary by referring to its key name, inside square brackets:
phone = {
    "brand": "Nokia",
    "model": "3310",
    "year": 2000
}

print(phone["model"])

# Accessing a key that does not exist is an error
# print(phone["price"])     # KeyError: 'price'

# There is also a method called get() that will give you the same result:
print(phone.get("model"))

# get() does not raise an error for a missing key, it returns None or a default value that you choose
print(phone.get("price"))
print(phone.get("price", "unknown"))

# Get Keys
# The keys() method will return a view object with all the keys in the dictionary.
keys = phone.keys()
print(keys)

# The view of the keys is linked to the dictionary, meaning that any changes done to the dictionary will be reflected in the keys view.
# Add a new item to the original dictionary, and see that the keys view gets updated as well:
phone["color"] = "blue"
print(keys)

# Get Values
# The values() method will return a view object with all the values in the dictionary.
values = phone.values()
print(values)

# The view of the values is linked to the dictionary, meaning that any changes done to the dictionary will be reflected in the values view.
# Make a change in the original dictionary, and see that the values view gets updated as well:
phone["year"] = 2001
print(values)

# Get Items
# The items() method will return each item in a dictionary, as (key, value) tuples in a view object.
pairs = phone.items()
print(pairs)

# The returned view is linked to the items of the dictionary, meaning that any changes done to the dictionary will be reflected in the items view.
phone["price"] = 59
print(pairs)

# Check if Key Exists
# To determine if a specified key is present in a dictionary use the in keyword:
if "model" in phone:
    print("Yes, 'model' is one of the keys in the phone dictionary")

# in checks the keys, not the values
print("Nokia" in phone)
print("Nokia" in phone.values())
