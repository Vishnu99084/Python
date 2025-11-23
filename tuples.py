"""
Tuples are ordered, immutable collection of items
"""
t=(1,2,3)
print(t)

#We can not modify or change the tuple if we change it becomes a new tuple.

#Adding Elements in tuples.
#concatenation.

t=t+(4,)
print(t)

#we add elements by converting it into a list and add element then convert nack to tuple.
lst=list(t)
lst.append(5)
t=tuple(lst)
print(t)

#To remove elements the process is convert it into list and remove element.
x=list(t)
x.remove(5)
t=tuple(x)
print(t)
