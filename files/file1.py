# Creating file
# file = open('./../loops/demo.txt', mode='x') # Relative position
# open('C:\\Seed\\Light-house\\Python-Evening-DEC\\exceptions\\demo.txt', mode='x') # Absolute position
# print("File created successfully...")

# Write mode
# file = open('demo.txt', mode='w')
# file.write("This is my second line")

# Append mode
# file = open('demo.txt', mode='a')
# file.write("\nThis is my second line")

# Read mode
# file = open('demo.txt')
# content = file.readline(2)
# print(content)
# # print(content.count('my'))

# file.close()



import os

# Delete file

# os.remove('demo.txt')
# print("File deleted...")


# os.mkdir('./../new_dir')
# print('Directory created...')

# os.rmdir('./../new_dir')
# print("Directory deleted...")

import shutil
shutil.rmtree('./../new_dir')
print("Directory deleted..")