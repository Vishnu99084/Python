"""strings are sequence of characters inside the quotes."""
NAME="Vishnu"

print(NAME[0])
print(NAME[1])
print(NAME[2])


#string slicing.

print(NAME[0:2])
print(NAME[3:6])
print(NAME[-3:])

#string functions like lower , upper,replace, strip.

print(NAME.lower())
print(NAME.upper())

#String formatting.
#1)f strings format.
NAME1="Vishnu"
AGE=20
print(f"My Name is {NAME1} and My Age is {AGE}")

#format method.

print("My Name is {0} and My Age is {1}".format("Vishnu",21))
