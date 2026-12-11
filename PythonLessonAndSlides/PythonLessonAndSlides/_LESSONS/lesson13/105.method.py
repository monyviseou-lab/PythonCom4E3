# Object Methods
# Objects can also contain methods. Methods in objects are functions that belong to the object.

# Create a method in the Student class, and execute it on an object:
class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def introduce(self):
        print("Hi, I am " + self.name + " from grade " + str(self.grade))

s1 = Student("Dara", 10)
s1.introduce()

# Note: The self parameter is a reference to the current instance of the class,
# and is used to access variables that belong to the class.

# The self Parameter
# It does not have to be named self, you can call it whatever you like, but it has to be the first parameter
# of any function in the class:
class Student:
    def __init__(me, name, grade):
        me.name = name
        me.grade = grade

    def introduce(me):
        print("Hi, I am " + me.name)

Student("Sok", 11).introduce()

# Methods can take parameters, return values, and change the object
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough money")
        else:
            self.balance -= amount
        return self.balance

acc = BankAccount("Vanna", 100)
print(acc.deposit(50))
print(acc.withdraw(500))
print(acc.withdraw(30))

# One method can call another with self
class Greeter:
    def hello(self):
        return "Hello"

    def greet(self, name):
        return self.hello() + ", " + name

print(Greeter().greet("Bopha"))
