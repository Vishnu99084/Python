"""
List is an Ordered, changeable(mutable) collection of items."""

fruits=["Apple","Banana","Mango"]
print(fruits)

#Accesing elements in list by indexing.
print(fruits[0])

#List slicing
print(fruits[0:2])

#Modifying Elements in the List.
fruits[2]="Orange"
print(fruits)

#Adding Elements.
#Using Append we can add elements at the last.

fruits.append("Banana")
print(fruits)

#using insert we can insert at particular positions
fruits.insert(4,"Guava")
print(fruits)

#using extend we can add multiple elements in the list.
fruits.extend(["Watermelon","Grapes"])
print(fruits)


#Removing Elements.
#using remove we can remove specific element from the list.

fruits.remove("Watermelon")
print(fruits)

#using pop we remove element by index.
fruits.pop(3)
print(fruits)

#using del we can delete elements or we can remove more elements at once.
del fruits[4]
print(fruits)

#slicing.
# del fruits[0:3]
# print(fruits)

#using clear we can remove all the elements from the list.
# fruits.clear()
# print(fruits)

#Loopinf through Lists.

for i in fruits:
    print(i)

# for i in range(len(fruits)):
#     print(fruits[i])

#List comprehension.
nums=[x for x in range(0,6)]
print(nums)

#we can filter the elements.
nums=[x for x in nums if x%2==0]
print(nums)

print(len(nums))

print(max(nums))
print(min(nums))

A=[3,6,7,8,4,9]
A.sort()
sorted(A)
print(A)
