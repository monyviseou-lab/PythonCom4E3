# When you convert from Python to JSON, Python objects are converted into the JSON (JavaScript) equivalent:

# Python      JSON
# dict        Object
# list        Array
# tuple       Array
# str         String
# int         Number
# float       Number
# True        true
# False       false
# None        null

import json

# Convert a Python object containing all the legal data types:
shop = {
    "name": "Corner Cafe",
    "open": True,
    "closed": False,
    "staff": ("Ana", "Ben"),
    "manager": None,
    "menu": [
        {"item": "Latte", "price": 3.5},
        {"item": "Tea", "price": 2.25}
    ]
}

print(json.dumps(shop))

# Format the Result
# The example above prints a JSON string, but it is not very easy to read, with no indentations and line breaks.
# The json.dumps() method has parameters to make it easier to read the result.
# Use the indent parameter to define the numbers of indents:
print(json.dumps(shop, indent=4))

# You can also define the separators, default value is (", ", ": "),
# which means using a comma and a space to separate each object, and a colon and a space to separate keys from values:
# Use the separators parameter to change the default separator:
print(json.dumps(shop, indent=4, separators=("; ", " -> ")))

# Order the Result
# The json.dumps() method has parameters to order the keys in the result:
# Use the sort_keys parameter to specify if the result should be sorted or not:
print(json.dumps(shop, indent=4, sort_keys=True))

# A compact version, without spaces
print(json.dumps({"a": 1, "b": [1, 2]}, separators=(",", ":")))

# Round trip: Python -> JSON -> Python
text = json.dumps(shop)
back = json.loads(text)
print(back["staff"])        # the tuple came back as a list
print(back["manager"])      # null came back as None
