# A RegEx, or Regular Expression, is a sequence of characters that forms a search pattern.
# RegEx can be used to check if a string contains the specified search pattern.

# RegEx Module
# Python has a built-in package called re, which can be used to work with Regular Expressions.
# Import the re module:
import re

# RegEx in Python
# When you have imported the re module, you can start using regular expressions:
# Search the string to see if it starts with "The" and ends with "Madrid":
txt = "The sun sets in Madrid"
x = re.search("^The.*Madrid$", txt)

if x:
    print("YES! We have a match!")
else:
    print("No match")

# RegEx Functions
# The re module offers a set of functions that allows us to search a string for a match:
# findall   Returns a list containing all matches
# search    Returns a Match object if there is a match anywhere in the string
# split     Returns a list where the string has been split at each match
# sub       Replaces one or many matches with a string

# The findall() Function
# The findall() function returns a list containing all matches.
# Return a list containing every occurrence of "in":
print(re.findall("in", "The train in Spain stays mainly"))

# The list contains the matches in the order they are found.
# If no matches are found, an empty list is returned:
print(re.findall("Lisbon", txt))

# The search() Function
# The search() function searches the string for a match, and returns a Match object if there is a match.
# If there is more than one match, only the first occurrence of the match will be returned:
# Search for the first white-space character in the string:
x = re.search("\\s", txt)
print("The first white-space character is located in position:", x.start())

# If no matches are found, the value None is returned:
print(re.search("Lisbon", txt))

# The split() Function
# The split() function returns a list where the string has been split at each match:
print(re.split("\\s", txt))

# You can control the number of occurrences by specifying the maxsplit parameter:
print(re.split("\\s", txt, maxsplit=2))

# The sub() Function
# The sub() function replaces the matches with the text of your choice:
# Replace every white-space character with the number 7:
print(re.sub("\\s", "7", txt))

# You can control the number of replacements by specifying the count parameter:
print(re.sub("\\s", "7", txt, count=2))

# Match Object
# A Match Object is an object containing information about the search and the result.
# Note: If there is no match, the value None will be returned, instead of the Match Object.
x = re.search("un", txt)
print(x)

# The Match object has properties and methods used to retrieve information about the search, and the result:
# .span()    returns a tuple containing the start-, and end positions of the match.
# .string    returns the string passed into the function
# .group()   returns the part of the string where there was a match

# Note the r in front of the pattern: it makes it a raw string, so the backslash is not treated as an escape character.
x = re.search(r"\bM\w+", txt)
print(x.span())
print(x.string)
print(x.group())
