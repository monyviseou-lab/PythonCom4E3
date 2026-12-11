# A reference of all the legal format codes for strftime():

# Directive   Description                                              Example
# %a          Weekday, short version                                   Wed
# %A          Weekday, full version                                    Wednesday
# %w          Weekday as a number 0-6, 0 is Sunday                     3
# %d          Day of month 01-31                                       31
# %b          Month name, short version                                Dec
# %B          Month name, full version                                 December
# %m          Month as a number 01-12                                  12
# %y          Year, short version, without century                     18
# %Y          Year, full version                                       2018
# %H          Hour 00-23                                               17
# %I          Hour 00-12                                               05
# %p          AM/PM                                                    PM
# %M          Minute 00-59                                             41
# %S          Second 00-59                                             08
# %f          Microsecond 000000-999999                                548513
# %z          UTC offset                                               +0100
# %Z          Timezone                                                 CST
# %j          Day number of year 001-366                               365
# %U          Week number of year, Sunday as the first day of week     52
# %W          Week number of year, Monday as the first day of week     52
# %c          Local version of date and time                           Mon Dec 31 17:41:00 2018
# %C          Century                                                  20
# %x          Local version of date                                    12/31/18
# %X          Local version of time                                    17:41:00
# %%          A % character                                            %
# %G          ISO 8601 year                                            2018
# %u          ISO 8601 weekday (1-7)                                   1
# %V          ISO 8601 week number (01-53)                             01

import datetime

# A fixed date, so the output is always the same: Tuesday 9 April 2024, 15:07:03
d = datetime.datetime(2024, 4, 9, 15, 7, 3, 548513)

print(d.strftime("%a"))
print(d.strftime("%A"))
print(d.strftime("%w"))
print(d.strftime("%d"))
print(d.strftime("%b"))
print(d.strftime("%B"))
print(d.strftime("%m"))
print(d.strftime("%y"))
print(d.strftime("%Y"))
print(d.strftime("%H"))
print(d.strftime("%I"))
print(d.strftime("%p"))
print(d.strftime("%M"))
print(d.strftime("%S"))
print(d.strftime("%f"))
print(d.strftime("%j"))
print(d.strftime("%U"))
print(d.strftime("%W"))
print(d.strftime("%u"))
print(d.strftime("%V"))
print(d.strftime("%%"))

# Combine the codes to build your own format
print(d.strftime("%d/%m/%Y"))
print(d.strftime("%A, %d %B %Y"))
print(d.strftime("%H:%M:%S"))
print(d.strftime("%I:%M %p"))

# strptime() does the opposite: it turns a string into a datetime object
parsed = datetime.datetime.strptime("25/12/2025 18:30", "%d/%m/%Y %H:%M")
print(parsed)
print(parsed.strftime("%A"))
