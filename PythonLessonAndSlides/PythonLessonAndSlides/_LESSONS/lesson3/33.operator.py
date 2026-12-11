# Bitwise operators are used to compare (binary) numbers:

# &     AND                     Sets each bit to 1 if both bits are 1
# |     OR                      Sets each bit to 1 if one of two bits is 1
# ^     XOR                     Sets each bit to 1 if only one of two bits is 1
# ~     NOT                     Inverts all the bits
# <<    Zero fill left shift    Shift left by pushing zeros in from the right and let the leftmost bits fall off
# >>    Signed right shift      Shift right by pushing copies of the leftmost bit in from the left, and let the rightmost bits fall off

# bin() shows the binary form of a number
print(bin(12))      # 0b1100
print(bin(10))      # 0b1010

# AND
# 12 is 1100 and 10 is 1010. The AND result is 1000, which is 8.
print(12 & 10)

# OR
# The OR result is 1110, which is 14.
print(12 | 10)

# XOR
# The XOR result is 0110, which is 6.
print(12 ^ 10)

# NOT
# ~x is the same as -(x + 1)
print(~12)

# Left shift: every shift to the left doubles the number
print(3 << 1)
print(3 << 3)

# Right shift: every shift to the right halves the number (rounded down)
print(40 >> 1)
print(40 >> 3)
