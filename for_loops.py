"""A for loop is used to iterate (loop) over:
a sequence (list, tuple, string, set)
a range of numbers
dictionary keys/values
any iterable object

for variable in iterable:
    statement(s)

"""
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)

#Looping through Range.
#range() generates numbers (NOT a list, but an iterable).
for i in range(5):
    print(i)

#custom step
for i in range(0, 10, 2):
    print(i)


#Looping through strings.
for ch in "Vishnu":
    print(ch)

#using break  for for loop.
for i in range(1, 6):
    if i == 3:
        break
    print(i)

#using continue for for loop.
for i in range(1, 6):
    if i == 3:
        continue
    print(i)
