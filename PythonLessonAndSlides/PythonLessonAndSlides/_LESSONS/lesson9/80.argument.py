# Passing Different Data Types
# You can send any data type as an argument, and it keeps its data type inside the function.

# Passing a list
def print_all(items):
    for item in items:
        print(item)


print_all(["pen", "book", "ruler"])


# Passing a dictionary
def show_person(person):
    print("Name:", person["name"])
    print("Age:", person["age"])


show_person({"name": "Nora", "age": 33})


# Return Values
# To let a function return a value, use the return statement.
def add(x, y):
    return x + y


result = add(8, 5)
print(result)


# Returning Different Data Types
# A function can return any data type, including lists and tuples.
def get_colors():
    return ["red", "green", "blue"]


colors = get_colors()
print(colors[0])
print(colors[2])


# Returning a tuple, and unpacking it
def min_and_max(numbers):
    return (min(numbers), max(numbers))


low, high = min_and_max([4, 9, 1, 7])
print("low:", low)
print("high:", high)


# Positional-Only Arguments
# You can specify that a function can have ONLY positional arguments by adding , / after the parameters.
def hello_pos(name, /):
    print("Hello", name)


hello_pos("Olga")

# Without , / you are allowed to use keyword arguments even if the function expects positional arguments:
def hello_any(name):
    print("Hello", name)


hello_any(name="Olga")

# But with , / you will get an error if you try to send a keyword argument:
# hello_pos(name="Olga")    # TypeError: hello_pos() got some positional-only arguments passed as keyword arguments


# Keyword-Only Arguments
# To specify that a function can have ONLY keyword arguments, add *, before the parameters.
def hello_kw(*, name):
    print("Hello", name)


hello_kw(name="Pia")

# With *, a positional argument gives an error:
# hello_kw("Pia")           # TypeError: hello_kw() takes 0 positional arguments but 1 was given


# Combine Positional-Only and Keyword-Only
# Parameters before / are positional-only, and parameters after * are keyword-only.
def total(a, b, /, *, c, d):
    return a + b + c + d


print(total(1, 2, c=3, d=4))
