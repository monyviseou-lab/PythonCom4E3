# Check String

# To check if a certain phrase or character is present in a string, we can use the keyword in.
sentence = "Practice makes perfect, so keep coding!"
print("perfect" in sentence)
print("Perfect" in sentence)    # case-sensitive

# Use it in an if statement:
if "coding" in sentence:
    print("Yes, 'coding' is in the sentence.")

# Check if NOT

# To check if a certain phrase or character is NOT present in a string, we can use the keyword not in.
print("lazy" not in sentence)

# Use it in an if statement:
if "lazy" not in sentence:
    print("No, 'lazy' is NOT in the sentence.")
