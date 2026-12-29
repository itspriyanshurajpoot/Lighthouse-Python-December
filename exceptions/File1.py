try:
    num1 = int(input("Enter the first number : "))
    num2 = int(input("Enter the second number : "))

    print(num1 / num2)

    print("Hello")

    l1 = [2, 1, 3,2]
    # l1[4] # IndexError


except ZeroDivisionError as e :
    print("We cannot divide a number with zero")

except ValueError as e:
    print("We cannot convert the input into integer")

except Exception :
    print("Something went wrong")

else:
    print("I am else block...")

finally : 
    print("I am finally block...")

