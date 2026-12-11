# The super() Function
# Python also has a super() function that will make the child class inherit all the methods and properties
# from its parent:
class Vehicle:
    def __init__(self, brand, wheels):
        self.brand = brand
        self.wheels = wheels

class Truck(Vehicle):
    def __init__(self, brand, load):
        super().__init__(brand, 6)      # no need to write the parent name or self
        self.load = load

t = Truck("Volvo", 20)
print(t.brand, t.wheels, t.load)

# By using the super() function, you do not have to use the name of the parent element,
# it will automatically inherit the methods and properties from its parent.

# Method Overriding
# If you add a method in the child class with the same name as a function in the parent class,
# the inheritance of the parent method will be overridden.
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def bonus(self):
        return self.salary * 0.05

class Manager(Employee):
    def bonus(self):
        return self.salary * 0.20

print(Employee("A", 1000).bonus())
print(Manager("B", 1000).bonus())

# Extend a parent method instead of replacing it: call super() inside it
class Intern(Employee):
    def bonus(self):
        return super().bonus() + 10

print(Intern("C", 500).bonus())

# Three levels
class A:
    def who(self):
        return "A"

class B(A):
    def who(self):
        return "B > " + super().who()

class C(B):
    def who(self):
        return "C > " + super().who()

print(C().who())
