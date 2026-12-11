# Create an Iterator
# To create an object/class as an iterator you have to implement the methods __iter__() and __next__() to your object.

# (Classes are explained in a later lesson, for now just look at how the two methods work together.)

# As you have learned in the Python Classes/Objects chapter, all classes have a function called __init__(),
# which allows you to do some initializing when the object is being created.

# The __iter__() method acts similar, you can do operations (initializing etc.), but must always return the iterator object itself.
# The __next__() method also allows you to do operations, and must return the next item in the sequence.

# Create an iterator that returns numbers, starting with 10, and each sequence will increase by 5:
class Numbers:
    def __iter__(self):
        self.a = 10
        return self

    def __next__(self):
        x = self.a
        self.a += 5
        return x


numbers = Numbers()
it = iter(numbers)

print(next(it))
print(next(it))
print(next(it))
print(next(it))

# StopIteration
# The example above would continue forever if you had enough next() statements, or if it was used in a for loop.
# To prevent the iteration from going on forever, we can use the StopIteration statement.
# In the __next__() method, we can add a terminating condition to raise an error if the iteration is done a specified number of times:

# Stop after 8 numbers:
class LimitedNumbers:
    def __iter__(self):
        self.a = 1
        return self

    def __next__(self):
        if self.a <= 8:
            x = self.a
            self.a += 1
            return x
        else:
            raise StopIteration


limited = LimitedNumbers()
it = iter(limited)

for x in it:
    print(x)


# A countdown iterator with its own start value
class Countdown:
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        self.current = self.start
        return self

    def __next__(self):
        if self.current < 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


for n in Countdown(3):
    print(n)

print(list(Countdown(5)))
