# One more value, or object in this case, evaluates to False, and that is if you have an object
# that is made from a class with a __len__ function that returns 0 or False:

class Basket():
    def __len__(self):
        return 0

basket = Basket()
print(bool(basket))

# Functions can Return a Boolean

# You can create functions that return a Boolean value:
def is_even(number):
    return number % 2 == 0

print(is_even(10))
print(is_even(7))

# You can execute code based on the Boolean answer of a function:
if is_even(8):
    print("YES!")
else:
    print("NO!")

# Python also has many built-in functions that return a boolean value,
# like the isinstance() function, which can be used to determine if an object is of a certain data type:
n = 3.14
print(isinstance(n, int))
print(isinstance(n, float))
print(isinstance("hi", str))

# A bool is a subclass of int: True behaves like 1 and False behaves like 0
print(True + True)
print(int(True), int(False))
