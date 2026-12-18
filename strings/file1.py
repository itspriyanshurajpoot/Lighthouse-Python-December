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