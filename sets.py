"""
A set is unordered,unindexed collection of unique elements."""
s={1,2,3,4}
print(s)

#sets are mutable, can be changed.
#set automatically removes the duplicates.

#Looping through set.
for i in s:
    print(i)

#adding elements.
s.add(5)
print(s)

#we can use update.
s.update([6,7])
print(s)


#removing elements.
s.remove(6) #if we use remove if the element is not present it will you error.
print(s)

#discard-if we use this if there is no element it does not give you error.
s.discard(7)
print(s)

#s.pop()
#s.clean() if we use this total elements will be removed from the set.

a={1,2,3,4}
b={3,4,6,7,8}
print(a.union(b)) #union.
print(a.intersection(b)) #intersection.
print(a.difference(b)) #difference a-b.
print(b.difference(a)) #b-a.
print(a^b) #symmetric difference.
