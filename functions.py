"""A function is a block of reusable code that performs a specific task.

    Why do we use functions?

    Avoid repeating code
    Make code organized
    Make code reusable
    Easy to maintain
    Helps break a large program into small parts
"""
def greet():
    """greet is a function name """
    print("Hello!")
greet()

#Functions with parameters.
def greet1(name):
    """greet1 is a function name that prints name"""
    print("Hello", name)

greet1("Vishnu")

#Functions with return value.
def add(a, b):
    """add is function that returns sum of two numbers."""
    return a + b

A= add(10, 20)
print(A)


#Types of Arugements.
#Positional Arguments-order matters.
def info(name, age):
    """info returns name and age."""
    print(name, age)

info("Vishnu", 21)

#Keyword Arguments-order does not matter.
info(age=21, name="Vishnu")

#default parameter
def greet2(name="Guest"):
    """greet2 return the name"""
    print("Hello", name)

greet2()
greet2("Vishnu")

#Arbitrary Arguments(*args)-Used when you don’t know how many arguments will be passed.

def total(*nums):
    """total function return sum of all numbers."""
    print(sum(nums))

total(1, 2, 3, 4)

#Keyword Arbitrary Arguments(**kwargs)-Used for passing variable number of key-value pairs.
def student(**details):
    """student return the details."""
    print(details)

student(name="Vishnu", age=21, marks=90)

#lambda -Small one-line functions without name.(Anonymous function)
square = lambda x: x * x
"""lamda is anonymous function."""
print(square(5))
