class ParentA :
    def greet(self):
        print("Good morning!")

class ParentB :
    def displaySalary():
        print("Your salary is 300000")

class ChildA(ParentA) : # Single Inheritance & Single level Inheritance
    def seyHello(self):
        print("Hello everyone")


cA = ChildA()
cA.greet()
cA.seyHello()

class ChildB(ChildA, ParentB): # Multilevel Inheritance and Miltple Inheritance
    def displayMessage(self):
        print("Welcome to the show...")

cB = ChildB()
cB.displaySalary()