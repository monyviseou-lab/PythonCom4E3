# JSON is a syntax for storing and exchanging data.
# JSON is text, written with JavaScript object notation.

# JSON in Python
# Python has a built-in package called json, which can be used to work with JSON data.
# Import the json module:
import json

# Parse JSON - Convert from JSON to Python
# If you have a JSON string, you can parse it by using the json.loads() method.
# The result will be a Python dictionary.

# some JSON:
text = '{ "name":"Lena", "age":27, "city":"Berlin"}'

# parse text:
data = json.loads(text)

# the result is a Python dictionary:
print(data["age"])
print(data)
print(type(data))

# Convert from Python to JSON
# If you have a Python object, you can convert it into a JSON string by using the json.dumps() method.

# a Python object (dict):
person = {
    "name": "Lena",
    "age": 27,
    "city": "Berlin"
}

# convert into JSON:
as_json = json.dumps(person)

# the result is a JSON string:
print(as_json)
print(type(as_json))

# You can convert Python objects of the following types, into JSON strings:
# dict, list, tuple, string, int, float, True, False, None

print(json.dumps({"name": "Lena", "age": 27}))
print(json.dumps(["tea", "coffee"]))
print(json.dumps(("tea", "coffee")))
print(json.dumps("hello"))
print(json.dumps(42))
print(json.dumps(3.14))
print(json.dumps(True))
print(json.dumps(False))
print(json.dumps(None))

# A JSON list becomes a Python list
numbers = json.loads("[1, 2, 3]")
print(numbers)
print(sum(numbers))
