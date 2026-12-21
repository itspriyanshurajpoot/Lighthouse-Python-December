# List :
# Ordered : Maintain the insertion order
# Mutable : We can change the value after creation
# Allow dublicates
# Store multiple values
# Allow indexing
# Dynamic sized array


# Creating List
# Using []
l1 = [1, 2, 3, 4, 5]

# Using list() constructor
l2 = list((1,2 , 3, 4))

print(type(l1), l1)
print(type(l2), l2)

# Nested list
l1 = [1, 2, 3, 4, ['A', 'B', True]]

# Indexing
print(l1[-1]) # ['A', 'B', True]
print(l1[-1][2]) # True

l2 = [1, 2, 3, [4, 5, 6, [7, 8, 9], 10, 11], 12, 13, True]
print(l2[3][4])
print(l2[3][3][1])

# Slicing
print(l2[1:5:1]) # [2, 3, [4, 5, 6, [7, 8, 9], 10, 11], 12]
print(l2[3][3][1::]) # [8, 9]
print(l2[3][-1:-4:-1]) # [11, 10, [7, 8, 9]]

# Adding elements
# append(object)
my_list = [1, 2, 3, 4]
my_list.append((40, 550)) # [1, 2, 3, 4, 40]
print(my_list)

# insert(index, object)
my_list.insert(2, 100) 
print(my_list) # [1, 2, 100, 3, 4, 40]

# entend(elements)
my_list.extend((9, 10, 11))
print(my_list) # [1, 2, 100, 3, 4, 40, 9, 10, 11]

# Modify
# By indexing
my_list = [1, 2,3 , 4]
my_list[2] = 30
print(my_list[2]) # 30

# By slicing
my_list[1:4:1] = 30, 40, 50
print(my_list) # [1, 30, 40, 50]

# Delete the element
# remove(element) : It will delete the first occurance of the element, if it is not present it will raise an error
my_list = [1, 2, 3, 4, 5, 1, 2, 3]
my_list.remove(2)
print(my_list) # [1, 3, 4, 5, 1, 2, 3]

# pop(index) : It will delete the element present at particular index and return it.
# If you won't pass the index, it will delete and return the last element

value = my_list.pop(2)
print(value, my_list) # 4 [1, 3, 5, 1, 2, 3]

value = my_list.pop()
print(value, my_list) # 3 [1, 3, 5, 1, 2]

# clear() : It will clear the list
my_list.clear()
print(my_list)

del my_list
print(my_list)