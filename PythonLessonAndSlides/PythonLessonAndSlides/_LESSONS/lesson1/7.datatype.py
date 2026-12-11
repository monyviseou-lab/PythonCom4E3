# Python has the following data types built-in by default, in these categories:

# Text Type:	    str
# Numeric Types:	int, float, complex
# Sequence Types:	list, tuple, range
# Mapping Type:	    dict
# Set Types:	    set, frozenset
# Boolean Type: 	bool
# Binary Types:	    bytes, bytearray, memoryview
# None Type:	    NoneType

# Example usage of different data types
# Text Type
text_example = "Hello, World!"
print(type(text_example))

# Numeric Types
int_example = 42
print(type(int_example))
float_example = 3.14
print(type(float_example))
complex_example = 1 + 2j
print(type(complex_example))

# Sequence Types
list_example = [1, 2, 3]
print(type(list_example))
tuple_example = (1, 2, 3)
print(type(tuple_example))
range_example = range(5)
print(type(range_example))

# Mapping Type
dict_example = {"key": "value"}
print(type(dict_example))

# Set Types
set_example = {1, 2, 3}
print(type(set_example))
frozenset_example = frozenset([1, 2, 3])
print(type(frozenset_example))

# Boolean Type
bool_example = True
print(type(bool_example))

# Binary Types
bytes_example = b"Hello"
print(type(bytes_example))
bytearray_example = bytearray(5)
print(type(bytearray_example))
memoryview_example = memoryview(bytes(5))
print(type(memoryview_example))

# None Type
none_example = None
print(type(none_example))
