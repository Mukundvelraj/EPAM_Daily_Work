class Car:
    def __init__(self, brand, model, speed):
        self.brand = brand
        self.model = model
        self.speed = speed

    def accelerate(self):
        self.speed += 10
        print(f"{self.brand} {self.model} speed is now {self.speed} km/h")

    def brake(self):
        self.speed -= 10
        if self.speed <= 0:
            self.speed = 0
        print(f"{self.brand} {self.model} speed is now {self.speed} km/h")


class ElectricCar(Car):
    def __init__(self, brand, model, speed, battery):
        super().__init__(brand, model, speed)
        self.battery = battery

    def accelerate(self):
        self.speed += 10
        print(f"{self.brand} {self.model} speed is now {self.speed} km/h")
    
    def brake(self):
        self.speed -= 10
        if self.speed <= 0:
            self.speed = 0
        print(f"{self.brand} {self.model} speed is now {self.speed} km/h")

    def charge(self):
        if self.battery == 100:
            print(f"{self.brand} {self.model} is fully charged.")
        else:
            print(f"{self.brand} {self.model} battery percentage is {self.battery} charged.")

car = Car("Toyota", "Innova",50)
car.accelerate()
car.brake()

ecar = ElectricCar("Tesla", "Model S",50, 80)
ecar.accelerate()
ecar.charge()

"""
from abc import ABC, abstractmethod

class Car(ABC):  
    def __init__(self, brand, model, speed):
        self.brand = brand
        self.model = model
        self.speed = speed

    @abstractmethod
    def accelerate(self):
        pass

    @abstractmethod
    def brake(self):
        pass


class ElectricCar(Car): 
    def __init__(self, brand, model, speed, battery):
        super().__init__(brand, model,speed)
        self.battery = battery

    def accelerate(self):
        self.speed += 20
        print(f"{self.brand} {self.model} accelerated to {self.speed} km/h")

    def brake(self):
        self.speed -= 10
        if self.speed < 0:
            self.speed = 0
        print(f"{self.brand} {self.model} slowed down to {self.speed} km/h")

    def charge(self):
        self.battery = 100
        print(f"{self.brand} {self.model} is fully charged.")

ecar = ElectricCar("Tesla", "Model 3",100 ,80)
ecar.accelerate()
ecar.brake()
ecar.charge()"""








