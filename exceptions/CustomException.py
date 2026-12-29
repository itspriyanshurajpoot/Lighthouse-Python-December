class AgeConnotBeNegative(Exception):
    pass

try:
    age = int(input("Enter the age"))

    if age < 0:
        raise AgeConnotBeNegative("Age cannot be negative")
    else:
        print("Correct age...")

except AgeConnotBeNegative as e:
    print(f"{e}")