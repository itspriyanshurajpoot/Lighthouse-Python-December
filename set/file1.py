# Set
# It is a data type in python
# Unordered 
# Mutable
# Doesn't allow indexing
# Doesn't allow dublicates


# Creating set
# Using {}
s1 = { 2, 3, 4, 5, "Hello"}

# Using set() constructor
s2 = set({1, 2, 3, 4})

print(s1, type(s1))
print(s2, type(s2))

# Adding element in a set
s1.add(True)
print(s1)

s1.update({1, 10, 30})
print(s1)

# Deleting elements
# remove(element) # Delete if element is present, if the element is not present it will raise KeyError
s1.remove(10)
print(s1)

# discard(element) : Delete if element is present, else it will do nothing
s1.discard(100)
print(s1)

# pop() : It will delete the arbitrary element and return it
value = s1.pop()
print(value, s1) 

# clear() : It will clear the set
# s1.clear()
# print(s1)

# Accessing element
if 50 in s1:
    print("Present")


# Set operations
A = {1, 2, 3, 4}
B = {4, 5, 6, 1}

# Union
print(A | B) # {1, 2, 3, 4, 5, 6}
A.union(B) 

# Intersection
print(A & B) # {1, 4}
A.intersection(B)

# Difference (Minus)
print(A - B) # {2, 3}
A.difference(B)

# Symmetric_difference
print(A ^ B) # {2, 3, 5, 6}
A.symmetric_difference(B)

C = {1, 2}
print(C.issubset(A)) # True
print(A.issuperset(C)) # True

D = {3, 4}
print(C.isdisjoint(D)) # True

# Frozzen Set : It is immutable set
frozeen_d = frozenset(D)
