# Python Try Except

# The try block lets you test a block of code for errors.
# The except block lets you handle the error.
# The else block lets you execute code when there is no error.
# The finally block lets you execute code, regardless of the result of the try- and except blocks.

# Exception Handling
# When an error occurs, or exception as we call it, Python will normally stop and generate an error message.
# These exceptions can be handled using the try statement:

# The try block will generate an exception, because total is not defined:
try:
    print(total)
except:
    print("An exception occurred")

# Since the try block raises an error, the except block will be executed.
# Without the try block, the program will crash and raise an error:
# print(total)      # NameError: name 'total' is not defined

# Many Exceptions
# You can define as many exception blocks as you want, e.g. if you want to execute a special block of code for a special kind of error:
# Print one message if the try block raises a NameError and another for other errors:
try:
    print(total)
except NameError:
    print("Variable total is not defined")
except:
    print("Something else went wrong")

# Common built-in exceptions:
# NameError           a name is not defined
# TypeError           an operation is used on the wrong type
# ValueError          the right type, but a bad value, e.g. int("abc")
# ZeroDivisionError   dividing by zero
# IndexError          a list index out of range
# KeyError            a dictionary key does not exist
# FileNotFoundError   a file does not exist

for bad in (lambda: 10 / 0, lambda: int("abc"), lambda: [1, 2][5], lambda: {"a": 1}["b"], lambda: "2" + 2):
    try:
        bad()
    except ZeroDivisionError:
        print("ZeroDivisionError")
    except ValueError:
        print("ValueError")
    except (IndexError, KeyError):      # several types in one except
        print("IndexError or KeyError")
    except TypeError:
        print("TypeError")

# Get the error message with  as
try:
    int("abc")
except ValueError as e:
    print("Error message:", e)
    print("Error type:", type(e))

# Else
# You can use the else keyword to define a block of code to be executed if no errors were raised:
# In this example, the try block does not generate any error:
try:
    print("Hello")
except:
    print("Something went wrong")
else:
    print("Nothing went wrong")

# Finally
# The finally block, if specified, will be executed regardless if the try block raises an error or not.
try:
    print(total)
except:
    print("Something went wrong")
finally:
    print("The 'try except' is finished")

# This can be useful to close objects and clean up resources:
# Try to open and write to a file that is not writable (here, a file that does not exist):
try:
    f = open("missing_file.txt")
    try:
        f.write("Lorem Ipsum")
    except:
        print("Something went wrong when writing to the file")
    finally:
        f.close()
except:
    print("Something went wrong when opening the file")
