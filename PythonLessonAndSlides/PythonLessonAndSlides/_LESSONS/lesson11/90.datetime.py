# A date in Python is not a data type of its own, but we can import a module named datetime to work with dates as date objects.

# Import the datetime module and display the current date:
import datetime

now = datetime.datetime.now()
print(now)

# Date Output
# When we execute the code from the example above the result will be something like this:
# 2026-10-10 14:35:12.482913
# The date contains year, month, day, hour, minute, second, and microsecond.

# The datetime module has many methods to return information about the date object.
# Here are a few examples, you will learn more about them later in this chapter:
# Return the year and the name of the weekday:
print(now.year)
print(now.month)
print(now.day)
print(now.strftime("%A"))

# Creating Date Objects
# To create a date, we can use the datetime() class (constructor) of the datetime module.
# The datetime() class requires three parameters to create a date: year, month, day.
birthday = datetime.datetime(2001, 8, 23)
print(birthday)

# The datetime() class also takes parameters for time and timezone (hour, minute, second, microsecond, tzone),
# but they are optional, and has a default value of 0, (None for timezone).
meeting = datetime.datetime(2025, 3, 14, 9, 30, 15)
print(meeting)
print(meeting.hour, meeting.minute, meeting.second)

# The strftime() Method
# The datetime object has a method for formatting date objects into readable strings.
# The method is called strftime(), and takes one parameter, format, to specify the format of the returned string:
# Display the name of the month:
print(birthday.strftime("%B"))
print(birthday.strftime("%d %B %Y"))

# Only the date, or only the time
today = datetime.date.today()
print(today)
print(datetime.time(18, 45))

# Date arithmetic with timedelta
one_week = datetime.timedelta(days=7)
print(birthday + one_week)
print(birthday - one_week)

# The difference between two dates is a timedelta
d1 = datetime.date(2025, 1, 1)
d2 = datetime.date(2025, 12, 25)
print(d2 - d1)
print((d2 - d1).days)

# Dates can be compared
print(d1 < d2)
