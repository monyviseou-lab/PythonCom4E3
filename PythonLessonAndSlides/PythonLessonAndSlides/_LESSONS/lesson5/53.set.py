# Access Set Items
# You cannot access items in a set by referring to an index or a key.
# But you can loop through the set items using a for loop, or ask if a specified value is present in a set, by using the in keyword.
animals = {"cat", "dog", "bird"}

# Loop through the set, and print the values:
for animal in animals:
    print(animal)

# Check if "dog" is present in the set:
print("dog" in animals)

# Check if "fish" is NOT present in the set:
print("fish" not in animals)

# Trying to use an index is an error
# print(animals[0])     # TypeError: 'set' object is not subscriptable

# Change Items
# Once a set is created, you cannot change its items, but you can add new items.
# To change a value, remove the old one and add the new one.
animals.remove("cat")
animals.add("fish")
print(sorted(animals))      # sorted() gives a list in a fixed order
