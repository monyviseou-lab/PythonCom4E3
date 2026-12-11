# This file is a module. It is used by 88.module.py and 89.module.py

# A module can contain functions:
def greeting(name):
    print("Hello, " + name)


# and variables of all types (arrays, dictionaries, objects etc):
person1 = {
    "name": "Mia",
    "age": 29,
    "country": "Spain"
}

# This block only runs when the file is run directly (python mymodule.py),
# and NOT when the file is imported by another file.
if __name__ == "__main__":
    print("mymodule.py was run directly")
