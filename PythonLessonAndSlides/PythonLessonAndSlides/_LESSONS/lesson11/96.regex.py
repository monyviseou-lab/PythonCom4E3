import re

txt = "The sun sets in Madrid at 8pm on 24 May"

# Metacharacters
# Metacharacters are characters with a special meaning:
# []    A set of characters                     "[a-m]"
# \     Signals a special sequence              "\d"
# .     Any character (except newline)          "he..o"
# ^     Starts with                             "^hello"
# $     Ends with                               "planet$"
# *     Zero or more occurrences                "he.*o"
# +     One or more occurrences                 "he.+o"
# ?     Zero or one occurrences                 "he.?o"
# {}    Exactly the specified number            "he.{2}o"
# |     Either or                               "falls|stays"
# ()    Capture and group

print(re.findall("s..s", txt))          # "s", any two characters, "s"
print(re.findall("^The", txt))          # starts with
print(re.findall("May$", txt))          # ends with
print(re.findall("su*n", txt))          # "s", zero or more "u", "n"
print(re.findall("s.+s", txt))          # greedy: as much as possible
print(re.findall("s.+?s", txt))         # the extra ? makes it non-greedy
print(re.findall("sets|rises", txt))    # either or
print(re.findall("\\d{2}", txt))        # exactly two digits in a row

# Special Sequences
# A special sequence is a \ followed by one of the characters in the list below:
# \A    Returns a match if the specified characters are at the beginning of the string        "\AThe"
# \b    Returns a match where the specified characters are at the beginning or at the end of a word      r"\bsun"  r"sun\b"
# \B    Returns a match where the specified characters are present, but NOT at the beginning (or at the end) of a word    r"\Bun"
# \d    Returns a match where the string contains digits (numbers from 0-9)       "\d"
# \D    Returns a match where the string DOES NOT contain digits                  "\D"
# \s    Returns a match where the string contains a white space character         "\s"
# \S    Returns a match where the string DOES NOT contain a white space character "\S"
# \w    Returns a match where the string contains any word characters (a-z, A-Z, 0-9, and _)    "\w"
# \W    Returns a match where the string DOES NOT contain any word characters     "\W"
# \Z    Returns a match if the specified characters are at the end of the string  "May\Z"

print(re.findall(r"\AThe", txt))
print(re.findall(r"\bs\w+", txt))       # words that start with s
print(re.findall(r"\bin\b", txt))       # "in" as a whole word
print(re.findall(r"\Bun", txt))         # "un" inside a word (in "sun")
print(re.findall(r"\d+", txt))          # one or more digits
print(re.findall(r"\D+", "ab12cd3"))    # one or more non-digits
print(re.findall(r"\s", "a b\tc"))      # white space characters
print(re.findall(r"\S+", "a b  c"))     # chunks without white space
print(re.findall(r"\W", "a-b c!"))      # characters that are not letters, digits or _
print(re.findall(r"May\Z", txt))

# Sets
# A set is a set of characters inside a pair of square brackets [] with a special meaning:
# [arn]         Returns a match where one of the specified characters (a, r, or n) is present
# [a-n]         Returns a match for any lower case character, alphabetically between a and n
# [^arn]        Returns a match for any character EXCEPT a, r, and n
# [0123]        Returns a match where any of the specified digits (0, 1, 2, or 3) are present
# [0-9]         Returns a match for any digit between 0 and 9
# [0-5][0-9]    Returns a match for any two-digit numbers from 00 and 59
# [a-zA-Z]      Returns a match for any character alphabetically between a and z, lower case OR upper case
# [+]           In sets, +, *, ., |, (), $,{} has no special meaning, so [+] means: return a match for any + character in the string

print(re.findall("[aeiou]", "Madrid"))
print(re.findall("[a-d]", "Madrid"))
print(re.findall("[^aeiou ]", "Madrid at"))
print(re.findall("[0-9]", txt))
print(re.findall("[A-Z]", txt))
print(re.findall("[+]", "1+2+3"))

# Flags
# re.IGNORECASE (re.I)  Case-insensitive matching
# re.MULTILINE  (re.M)  ^ and $ match at the start/end of each line
# re.DOTALL     (re.S)  Makes . match all characters, including newline
print(re.findall("the", txt))
print(re.findall("the", txt, re.IGNORECASE))

lines = "one\ntwo\nthree"
print(re.findall("^t", lines, re.MULTILINE))

# Groups: use () to capture parts of a match
m = re.search(r"(\d+)(am|pm)", txt)
print(m.group(0), m.group(1), m.group(2))
print(m.groups())

# A practical example: check a simple e-mail format
email = "sam@example.com"
if re.fullmatch(r"[\w.]+@[\w.]+\.\w+", email):
    print("Looks like an e-mail address")
