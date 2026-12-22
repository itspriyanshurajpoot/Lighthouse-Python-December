# Tuple :
# It is sequence data type in python
# Immutable
# Ordered
# Allow dublicates
# Allow indexing
# Faster and more memory efficient that list
# It can store homogeneous and heterogeneous type element


# Creating tuple
# Using ()
my_tuple1 = (1, 2, 3, "Hello", True)

# Using tuple() constructor
my_tuple2 = tuple([1, 2, 3, "Hello", True])

print(type(my_tuple1))
print(type(my_tuple2))

# Nested tuple
my_tuple3 = (1, 2, 3, (4, 4, 6, (2, 3)))


# Iterating through tuple
for element in my_tuple2:
    print(element)

# enumerate() : It will give both index and value
for index, value in enumerate(my_tuple2):
    if value == 3:
        print(index)



my_list = [1, 2, 3, 40]
for index, value in enumerate(my_list):
    if value == 3:
        my_list[index] = 300


t1 = (1, 2, 3, 4, 5, (6, 7, 8), 9)
t2 = (100, 200, 300)

# Indexing
t1[2] # 3
t1[-3] # 5

# Slicing
print(t1[3:-1:1])

# Tuple immutibility
# t1[2] = 20 # Error


# Concatination
print(t1 + t2) #  (1, 2, 3, 4, 5, (6, 7, 8), 9, 100, 200, 300)

# Repitation
print(t2 * 3) # (100, 200, 300, 100, 200, 300, 100, 200, 300)

# Packing
a = 10, 20, 30, 40
print(a, type(a))

# Unpacking
b, c, d, e = a
print(b, c, d, e)

# Tuple methods
print(a.index(10)) # 0
print(a.count(10)) # 1

# Advantage of tuple
# Faster than list
# Memory efficient
# Hashing (can be use as key of dictionary)

