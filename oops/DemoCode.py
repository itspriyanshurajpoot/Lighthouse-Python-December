class Boy :
    def __init__(self, name1, age1, aN):
        self.name = name1
        self.age = age1
        self.__aadhar = aN

    def setAadhar(self, aN):
        self.__aadhar = aN

    def getAadhar(self):
        return self.__aadhar

    def __str__(self):
        return f"Name is {self.name}, Age is {self.age}"


class Student(Boy):
    def __init__(self, name, age, aN, student_id):
        super().__init__(name, age, aN)
        self.student_id = student_id

    def __str__(self):
        return f"Name is {self.name}, Age is {self.age} and Student id is {self.student_id}, Addhar no is {self.getAadhar()}"
        
s1 = Student("ABC", 20, 232423, 101)
print(s1)
