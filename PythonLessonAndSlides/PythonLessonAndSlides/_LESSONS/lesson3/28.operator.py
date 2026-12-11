# Assignment operators are used to assign values to variables:

# Operator    Example       Same As
# =           x = 5         x = 5
# +=          x += 3        x = x + 3
# -=          x -= 3        x = x - 3
# *=          x *= 3        x = x * 3
# /=          x /= 3        x = x / 3
# %=          x %= 3        x = x % 3
# //=         x //= 3       x = x // 3
# **=         x **= 3       x = x ** 3
# &=          x &= 3        x = x & 3
# |=          x |= 3        x = x | 3
# ^=          x ^= 3        x = x ^ 3
# >>=         x >>= 3       x = x >> 3
# <<=         x <<= 3       x = x << 3
# :=          print(x := 3) x = 3
#                           print(x)

score = 10
print(score)

score += 5
print(score)    # 15

score -= 3
print(score)    # 12

score *= 2
print(score)    # 24

score /= 4
print(score)    # 6.0

score **= 2
print(score)    # 36.0

score //= 5
print(score)    # 7.0

score %= 4
print(score)    # 3.0

# The walrus operator (:=) assigns a value to a variable as part of a larger expression
names = ["Ann", "Ben", "Cara", "Dev"]

if (size := len(names)) > 2:
    print(f"The list has {size} names")
