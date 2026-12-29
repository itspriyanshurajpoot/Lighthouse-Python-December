from abc import ABC, abstractmethod

class PayementGateway(ABC) :

    @abstractmethod
    def doPayement(self):
        pass

    def hello(self):
        pass

# We can create the object a Abstract class until it have some abstract function
class UPIPayementGateway(PayementGateway):
    def doPayement(self):
        print("I am UPI payement gateway")

UPIPayementGateway()