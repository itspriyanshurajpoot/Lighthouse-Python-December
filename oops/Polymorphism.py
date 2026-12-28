class ParentA :
    def greet(self):
        print("Good morning!")

class ChildA(ParentA) : # Single Inheritance & Single level Inheritance
    def seyHello(self):
        print("Hello everyone")

    def greet(self):
        print("Suprabhat!")


pA = ParentA()
pA.greet() # Good morning!

cA = ChildA()
cA.greet() # Suprabhat!