# Types of funcions
# 1. Built-in function : Functions given by the python
# eg: print(), input(), int(), type(), len() etc
# Everyone can use that function


# 2. User defined function : Functions created by the user itself.
# Can be used by the owner itself.

# There are two parts of function
# Declaration
def greet():
    print("Good morning")


def countElement(collection, element):
    count = 0
    for value in collection:
        if value == element:
            count += 1

    return count

# Calling
greet()
value = countElement([1, 2, 3, 4, 5, 1], 2)
print(value)


# On the basis of argunments, there are 5 types of functions
# 1. Positional argument
def sum(a, b):
    print(a + b)

sum(2, 3)

# 2. Keyword argument
def minus(a, b):
    print(a - b)

minus(b = 2, a = 4)

# 3. Default argunments
def multiply(a, b = 10):
    print(a * b)

multiply(4)

# 4. Arbitrary variable length argument
def sumOfElement(*a):
    print(type(a))
    sum = 0
    for element in a:
        sum += element

    print(sum)

sumOfElement(3, 2, 4, 5, 1)

# Arbitrary key worded argunment
def keyWorded(**a):
    for key in a:
        print(key, a[key], sep=":")

keyWorded(name="ABC", age=20)