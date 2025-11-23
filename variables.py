"""
This module is to explain about variables.
"""

X= "Vishnu"
print(X)

#In python we do not need to declare the data type it automatically changes according to it.
A=10  #here  A acts as Int.
A="Hello" #here A acts as string.
print(A)
print(A)

#variable names are case sensitive. Here age ,Age,AGE are three different Variables.
age=20
Age=21
AGE=22
print(age)
print(Age)
print(AGE)

#variable name can be snake_case also like Student_name.
student_name="Vishnu"
print(student_name)

#Global Variable
Z=10
def show():
    """ 
    Show function used to print global variable.
    """
    print(Z)

show()
