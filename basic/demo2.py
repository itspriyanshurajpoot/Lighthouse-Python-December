name = "ABC"
age = 23

# My name is ABC and age is 23

# Comma
print("My name is", name, "and age is", age, sep="-", end="\n")


# Concatination
print("My name is " + name + " and age is " + str(age))

# % formatting
print("My name is %s and age is %d"%(name, age))

# str.format()
print("My name is {} and age is {}".format(name, age))

# f-string formatting
print(f"My name is {name} and age is {age}")


# Operators
# 1. Arithmatic operators : +, -, *, /, //, %, **
a = 10
b = 3

print(a + b) # 13
print(a - b) # 7
print(a * b) # 30
print(a / b) # 3.333333
print(a // b) # 3
print(a % b) # 1
print(a ** b) # 1000

# Assignment operator : =, +=, -=, *=, /=, //=, %=, **=
# Logical operator : and, or, not
# Comparision/Conditional Operator : ==, >, >=, <, <=, !=

# Identity operator : is, is not
# Immutable : Immutable means we cannot change the value of the object once it is created, if we try to do so, a new object gets created and the reference refers the new object
t1 = (1, 2, 3)
t2 = (1, 2, 3, 4)

print(t1 is t2)

# Mutable : We can change the value after creation
l1 = [1, 2, 3]
l2 = [1, 2, 3]

print(l1 is  l2) # False : Because it compares memory address
print(l1 == l2) # True : Because it compares the content

# Membership operator : (IN, NOT IN)
l1 = [10, 20, 30]
print(100 in l1)

# Bitwise operator
print(11 & 15) # 11
print(11 | 15) # 15
print(11 ^ 15) # 15
print(15 >> 2) # 3
print(15 << 2) # 60