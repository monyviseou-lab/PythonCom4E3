# Python Encapsulation
# Encapsulation is about protecting data inside a class.
# It means keeping properties "private" so they can only be changed through the class's own methods.

# Private Properties
# In Python, you can make a property private by using a double underscore __ prefix:
class Safe:
    def __init__(self, code):
        self.__code = code          # private

    def check(self, guess):
        return guess == self.__code

s = Safe(1234)
print(s.check(1234))
# print(s.__code)       # AttributeError: 'Safe' object has no attribute '__code'

# Note: Python does this by renaming the property to _Safe__code ("name mangling"), so it is hidden, not locked.
print(s._Safe__code)

# Single underscore: a convention meaning "internal, please don't touch"
class Config:
    def __init__(self):
        self._debug = True

print(Config()._debug)      # works, but you were warned

# Private Methods
class Login:
    def __hash(self, text):
        return len(text) * 7

    def register(self, password):
        self.stored = self.__hash(password)
        return self.stored

print(Login().register("secret"))

# Getters and setters: control how a private value is read or changed
class Thermometer:
    def __init__(self, celsius):
        self.__celsius = celsius

    def get_celsius(self):
        return self.__celsius

    def set_celsius(self, value):
        if value < -273.15:
            print("Below absolute zero!")
        else:
            self.__celsius = value

t = Thermometer(20)
t.set_celsius(-500)
t.set_celsius(25)
print(t.get_celsius())

# The @property decorator: getters and setters that look like normal properties
class Player:
    def __init__(self, hp):
        self._hp = hp

    @property
    def hp(self):
        return self._hp

    @hp.setter
    def hp(self, value):
        self._hp = max(0, min(100, value))      # keep between 0 and 100

p = Player(50)
p.hp = 250
print(p.hp)
p.hp = -5
print(p.hp)
