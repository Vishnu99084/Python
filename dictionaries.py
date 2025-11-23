"""
Dictionaries are unordered,mutable and stored data in key-value pairs.
python 3.7 version - dictionaries are ordered.
python 3.6 and earlier-dictionaries are unordered.
"""

d={
    "name":"Vishnu",
    "age":20,
    "country":"India"
}
print(d)

d["age"]=21
print(d)

print(d["name"])
print(d.get("age")) # use getter method to acces the element.

#Adding elements.
d["Course"]="CSE"
print(d)

d.update({"age":20})
print(d)

#Removing elements.
d.pop("Course") #using pop.
print(d)

#looping through the dictionary.
for i in d:
    print(i)

for i,j in d.items(): # getting both key and value
    print(i,j)

for i in d.values(): # looping only values.
    print(i)

#Dictionary comprehension.
square={x:x*x for x in range(1,6)}
print(square)
