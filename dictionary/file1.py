# Dictionary : 
# It is a data type in python which store element in key-value pair
# Ordered
# Mutable
# Allow multiple elements (Homogeneous or Heterogeneous)
# Doesn't allow dublicate key
# Value can be dublicate


# Creating dictionary
# 1. Using {}
student_detail = {
    "name" : "Pratik",
    "age" : 22,
    "course" : ["SQL", "Python"],
    "address" : {
        "city" : "Pune",
        "state" : "Maharashtra"
    }
}

# 2. By using dict() constructor
employee_details = dict(name="ABC", salary= 20000)

print(f"Student details is {student_detail}", type(student_detail))
print(f"Employee details is {employee_details}", type(employee_details))


# Accessing elements in dictionary
print(student_detail["address"] )
print(student_detail["age"]) 

# Iterating
for key in student_detail:
    print(key, student_detail[key], sep=":")


print("-------------------------------------")
for value in student_detail.values():
    print(value)

print("-------------------------------------")
for key, value in student_detail.items() :
    print(key, value, sep=":")


# Adding or updating element in dictionary
print(student_detail)

# If the key is not present, then it will add new key value pair
student_detail["gender"] = 'M'
print(student_detail)

# If the key is already present, then it will update the value of a key
student_detail["age"] = 30
print(student_detail)

# Deleteing elements
# 1. pop(key) : Delete the key and value and return the value
value = student_detail.pop("name")
print(value, student_detail)

# 2. popitem() : Delete and return last inserted key value
key, value = student_detail.popitem()
print(key, value, student_detail)

# del
del student_detail["age"]
print(student_detail)

# clear() : It will clear the dictionary
student_detail.clear()
print(student_detail)

student_detail = {
    "name" : "Pratik",
    "age" : 22,
    "course" : ["SQL", "Python"],
    "address" : {
        "city" : "Pune",
        "state" : "Maharashtra"
    }
}