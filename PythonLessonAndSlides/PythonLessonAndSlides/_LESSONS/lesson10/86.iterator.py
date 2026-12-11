# An iterator is an object that contains a countable number of values.
# An iterator is an object that can be iterated upon, meaning that you can traverse through all the values.
# Technically, in Python, an iterator is an object which implements the iterator protocol,
# which consist of the methods __iter__() and __next__().

# Iterator vs Iterable
# Lists, tuples, dictionaries, and sets are all iterable objects. They are iterable containers which you can get an iterator from.
# All these objects have an iter() method which is used to get an iterator:

# Return an iterator from a tuple, and print each value:
planets = ("Mars", "Venus", "Earth")
it = iter(planets)

print(next(it))
print(next(it))
print(next(it))

# Calling next() after the last value raises StopIteration
# print(next(it))     # StopIteration

# Even strings are iterable objects, and can return an iterator:
word = "Python"
it = iter(word)

print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))

# Looping Through an Iterator
# We can also use a for loop to iterate through an iterable object:
for planet in planets:
    print(planet)

for letter in word:
    print(letter)

# The for loop actually creates an iterator object and executes the next() method for each loop.

# This is what a for loop does behind the scenes:
it = iter(planets)
while True:
    try:
        planet = next(it)
    except StopIteration:
        break
    print(planet)

# next() can take a default value, to use instead of raising StopIteration
it = iter([1, 2])
print(next(it, "done"))
print(next(it, "done"))
print(next(it, "done"))
