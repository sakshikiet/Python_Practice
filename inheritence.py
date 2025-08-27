class Car:
    def __init__(self, type):
        self.type = type

    @staticmethod
    def Start():
        print("Car Started")

    @staticmethod
    def Stop():
        print("Car Stopped")

class Toyota(Car):
    def __init__(self, name, type):
        self.name = name
        super().__init__(type)
        

car = Toyota('mercedes', 'electric')
print(car.type)
car.Stop()    
