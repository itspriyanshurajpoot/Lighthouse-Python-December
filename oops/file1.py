class Student :

    #Constructor : It is a special type of function which calls automatically during the object creation
    # It mainly used for object initialization
    def __init__(self, name1, age1, gender1, bg):
        self.name = name1
        self.age = age1
        self.gender = gender1
        self.bloodGroup = bg

    def displayName(self):
        print(f"Name is {self.name}")

    def __str__(self):
        return f"Name is {self.name}, Age is {self.age}, Gender is {self.gender}, BllodGroup is {self.bloodGroup}"

    @classmethod
    def initializeClassProperty(cls, cn):
        cls.collegeName = cn

    @classmethod
    def displayClassProperty(cls):
        print(f"Collage name is {cls.collegeName}")    


std1 = Student("Rishi", 20, 'Male', 'A+')
value = std1
print(value)


std2 = Student("Mani", 23, 'Male', 'O+')
print(std1)


Student.initializeClassProperty("MNOPQR")
Student.displayClassProperty()
std1.initializeClassProperty("PQRS")
std1.displayClassProperty()

Student.displayName()
