# Keywords : The words having a pre-defined meaning for python is called keywords

import keyword
print(keyword.kwlist) # display all the keywords in python
print(keyword.iskeyword('assertt')) # check the word is keyword or not

# Identifiers : Identifers are the name of objects (variables, classes, functions, modules etc)
# Rules : 
# 1. We cannot use keywords 
# 2. We cannot use spaces in our identifiers
# 3. We can only use (A-Z, a-z, 0-9, _)
# 4. We cannot use special caracter (except _) in our identifiers
# 5. We can use digits only in mid or last of the identifier


# Variables : Variables are identifers which help us to refer a memory location (Variable is something which hold some value).
num1 = 20
myName = "Rishi"

# Literals : Literals the values which store in memory.

# Comments : These are the lines of code which ignored by the python. We write comments for our own purpose/understanding.
# There are two types of comments
# 1. Single line comments (#) 
# 2. Multi line comments ("""   """, '''    ''')

# Constants : Constants means we cannot change the value of the variable once it gets initialized.

# Data types : There are 9 data types in python
age = 20
salary = 30000.0
cmpNum = 3 + 5j
isPrime = True
name = "Rishi"
marks_list = [30, 35, 45, 34]
names_tuples = ("Priyanshu", "Rishi", "Siddhi")
my_set = {"Name", 30, 45.6}
student_detail = {
    "name" : "ABC",
    "age" : 30,
    "class" : 12,
    "courses" : ["SQL", "Python", "PowerBI"]
}

# type() : It helps to findout the type of data
print(type(age))
print(type(salary))
print(type(cmpNum))
print(type(isPrime))
print(type(marks_list))
print(type(names_tuples))
print(type(my_set))
print(type(student_detail))

# Type conversion/casting : The process of converting the type of a value from one data type to another is called type casting/convertion.
# 1. Implicit : Automatically done by the python
x = 10
y = 20.5

z = x + y
print(z, type(z))

# 2. Explicit : We have to convert manually
name = 'Priyanshu'
age = 23

msg = "My name is " + name + " and age is " + str(age)
print(msg)

# Functions to convert data type
# str(x) : convert x into string
# int(x) : convert x into integer
# float(x) : convert x into float
# complex(x) : convert x into complex number
# bool(x) : convert x into boolean
# list(x) : convert x into list
# tuple(x) : convert x into tuple
# set(x) : convert x into set
# dict(x) : convert x into dictionaries.

# Question : Take two number from the user and display the sum

num1 = int(input("Enter the first number : "))
num2 = int(input("Enter the second number : "))

print(num1 + num2)