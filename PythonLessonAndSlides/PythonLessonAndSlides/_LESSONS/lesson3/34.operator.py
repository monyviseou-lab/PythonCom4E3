# Operator Precedence

# Operator precedence describes the order in which operations are performed.
# The precedence order is described in the table below, starting with the highest precedence at the top:

# ()                                                    Parentheses
# **                                                    Exponentiation
# +x  -x  ~x                                            Unary plus, unary minus, and bitwise NOT
# *  /  //  %                                           Multiplication, division, floor division, and modulus
# +  -                                                  Addition and subtraction
# <<  >>                                                Bitwise left and right shifts
# &                                                     Bitwise AND
# ^                                                     Bitwise XOR
# |                                                     Bitwise OR
# ==  !=  >  >=  <  <=  is  is not  in  not in          Comparisons, identity, and membership operators
# not                                                   Logical NOT
# and                                                   AND
# or                                                    OR

# Parentheses have the highest precedence, meaning that expressions inside parentheses must be evaluated first:
print((5 + 3) * (5 - 3))

# Multiplication * has higher precedence than addition +, and therefore multiplications are evaluated before additions:
print(50 + 4 * 6)

# Exponentiation ** is evaluated before multiplication
print(2 * 3 ** 2)
print((2 * 3) ** 2)

# If two operators have the same precedence, the expression is evaluated from left to right.
# Addition + and subtraction - has the same precedence, and therefore we evaluate the expression from left to right:
print(10 - 4 + 8 - 2)

# Division and multiplication also go from left to right
print(100 / 5 * 2)

# Logical operators: not, then and, then or
print(True or False and False)      # and goes first, so this is True or (False and False)
print((True or False) and False)
print(not True or True)             # (not True) or True
