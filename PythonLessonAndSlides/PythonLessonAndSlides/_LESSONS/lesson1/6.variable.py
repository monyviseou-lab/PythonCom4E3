# global variables

# In python indentation is important

# example 1
x = "Hello"
def myfunc1():
    print(x)

myfunc1()
print(x)

# example 2
x = "Hello"
def myfunc2():
  x = "Hello World"
  print("Python is " + x)

myfunc2()
print(x)

# example 3
x = "Hello"
def myfunc3():
  global x
  x = "Hello World"
  print("Python is " + x)

myfunc3()
print(x)
