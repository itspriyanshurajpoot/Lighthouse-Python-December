# String : It is an in-built class in python which help us to handle the set of characters.
# It is immutable.

# Various way to create string
# Using ("")
sentence1 = "SEED Infotech"
print(type(sentence1))

# Using ('')
sentence2 = 'SEED Infotech'
print(type(sentence2))

# Using 
sentence3 = """
This is a multi line comment.
"""
print(type(sentence3))

sentence4 = '''
    This is an multi line comment
'''

print(type(sentence4))

# Indexing :
institute = "SEED Infotech"
print(institute[3]) # D
print(institute[-10]) # D

# Slicing
print(institute[0:4:1]) # SEED
print(institute[-5:-9:-1]) # ofnI
print(institute[-5:-9:]) # 
print(institute[::-1]) # hcetofnI DEES


# Iterating through string
# for i in institute:
#     if(i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u' or i == 'A' or i == 'E' or i == 'I' or i == 'O' or i == 'U'):
#         print(i)


for i in institute:
    vowels = "aeiouAEIOU"
    if i in vowels :
        print(i)


# Compare two strings
str1 = "ABC"
str2 = "ABC"

print(str1 is str2) # 
print(str1 == str2) # 


# String repetition
print(str1 * 2)

# Membership 
print('A' in str1) # True

# Escape sequence
# \n, \t, \", \'
print("Hello\nWorld")
print("Hello\tWorld")
print("Hello \"World\"") # Hello "World"
print('Hello \'World\'') # Hello 'World'

# String formatting
name = "Rishi"
age = 30
# Comma
print("My name is", name, "and age is", age, sep="-")

# Concatination
print("My name is " + name + " and age is " + str(age))

# % formatting
print("My name is %s and age is %d"%(name, age))

# str.format()
print("My name is {} and age is {}".format(name, age))

# f-string
print(f"My name is {name} and age is {age}")

# In-built functions
name = "    Hello World  "
name1 = "Hello World"
print(name.lower()) # "      hello world    "
print(name.upper()) # "     HELLO WORLD     "
print(name.strip()) # "Hello World"
print(name1.capitalize()) # Hello world
print(name1.title()) # Hello World
print(name1.count('o')) # 2
print(name1.index('o', 5))