# Python has a set of built-in methods that you can use on strings.

# Note: all string methods return new values. They do not change the original string.

# Changing case:   capitalize(), casefold(), lower(), upper(), swapcase(), title()
# Searching:       count(), find(), rfind(), index(), rindex(), startswith(), endswith()
# Checking:        isalnum(), isalpha(), isascii(), isdecimal(), isdigit(), isidentifier(),
#                  islower(), isnumeric(), isprintable(), isspace(), istitle(), isupper()
# Splitting:       split(), rsplit(), splitlines(), partition(), rpartition()
# Joining:         join()
# Aligning:        center(), ljust(), rjust(), zfill(), expandtabs()
# Trimming:        strip(), lstrip(), rstrip()
# Replacing:       replace(), translate(), maketrans()
# Formatting:      format(), format_map()
# Encoding:        encode()

s = "the quick brown fox"

# Changing case
print(s.capitalize())     # first character upper case
print(s.title())          # first character of each word upper case
print(s.swapcase())       # swaps upper and lower case
print("Straße".casefold())  # a stronger lower() for comparing text

# Searching
print(s.count("o"))       # how many times "o" appears
print(s.find("quick"))    # position of the first match
print(s.find("slow"))     # -1 when nothing is found
print(s.index("brown"))   # like find(), but raises ValueError when nothing is found
print(s.startswith("the"))
print(s.endswith("dog"))

# Checking
print("abc123".isalnum())
print("abc".isalpha())
print("2024".isdigit())
print("   ".isspace())
print("Hello World".istitle())
print("my_var".isidentifier())

# Joining and splitting
words = ["red", "green", "blue"]
joined = "-".join(words)
print(joined)
print(joined.split("-"))
print("a=b=c".partition("="))     # splits at the first match into 3 parts
print("a=b=c".rpartition("="))    # splits at the last match
print("one\ntwo\nthree".splitlines())

# Aligning
print("cat".center(11, "-"))
print("cat".ljust(8, ".") + "|")
print("cat".rjust(8, ".") + "|")
print("42".zfill(6))
