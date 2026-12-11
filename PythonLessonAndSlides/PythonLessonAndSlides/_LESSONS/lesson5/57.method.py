# Python has a set of built-in methods that you can use on sets.

# add()                           Adds an element to the set
# clear()                         Removes all the elements from the set
# copy()                          Returns a copy of the set
# difference()                    Returns a set containing the difference between two or more sets          (-)
# difference_update()             Removes the items in this set that are also included in another set       (-=)
# discard()                       Removes the specified item
# intersection()                  Returns a set, that is the intersection of two other sets                 (&)
# intersection_update()           Removes the items in this set that are not present in other set(s)       (&=)
# isdisjoint()                    Returns whether two sets have a intersection or not
# issubset()                      Returns whether another set contains this set or not                      (<=)
# issuperset()                    Returns whether this set contains another set or not                      (>=)
# pop()                           Removes an element from the set
# remove()                        Removes the specified element
# symmetric_difference()          Returns a set with the symmetric differences of two sets                  (^)
# symmetric_difference_update()   Inserts the symmetric differences from this set and another             (^=)
# union()                         Return a set containing the union of sets                                 (|)
# update()                        Update the set with the union of this set and others                      (|=)

small = {1, 2}
big = {1, 2, 3, 4}
other = {7, 8}

# issubset() - every item of small is in big
print(small.issubset(big))
print(small <= big)
print(small < big)          # a proper subset: big has more items

# issuperset() - big contains every item of small
print(big.issuperset(small))
print(big >= small)

# isdisjoint() - the two sets have no items in common
print(big.isdisjoint(other))
print(big.isdisjoint(small))

# copy() - a separate set
backup = big.copy()
big.add(5)
print(big)
print(backup)

# Built-in functions that work on sets
print(len(big))
print(min(big))
print(max(big))
print(sum(big))
