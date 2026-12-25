class Boy :
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.gender = 'Male'
        self.__gf = "Unknown"

    def setGf(self, name):
        self.__gf = name

    def getGf(self, name):
        if name == 'Ram':
            return self.__gf

b1 = Boy("ABC", 20)
print(b1.gender)
b1.setGf('PQR')
print(b1.getGf('Ram'))
