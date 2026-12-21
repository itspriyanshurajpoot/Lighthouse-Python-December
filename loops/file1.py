# Loops
l1 = [10, 20, 30, 40]

sum = 0
for element in l1:
    sum += element

print(f"Sum of all elements are {sum}")

name = "Hello"
for i in name :
    print(i)

# # range() --> It is used to generate a sequence of numbers
# # range([start], stop, [step])
for element in range(100,1, -1):
    print(element, end=" ")

print()

# while()
count = 0
while(count <= 11):
    pass



for i in range(1, 10):
    if (i == 3):
        break
    print(i)

else:
    print("Loop executed successfully..")

name = "ABC"
print(type(name))