"""Create a base class Vehicle that stores details like brand, model, and year. Derive 
a class Car from it which adds attributes like fuel_type and num_doors. Implement 
methods to display complete details and calculate vehicle tax based on fuel type."""
 
"""Single – Inheritance"""

from abc import ABC,abstractmethod 
class Vechile(ABC): 
    def __init__(self,brand,model,year): 
        self.brand = brand 
        self.model = model 
        self.year = year 
     
    @abstractmethod 
    def fuel_type(self): 
        pass 
    @abstractmethod 
    def num_door(self): 
        pass 
     
    def v_display(self): 
        print(f"The {self.brand} has the best {self.model} for the {self.year}") 
 
class Car(Vechile): 
    def __init__(self,brand,model,year,fuel,door,price): 
        super().__init__(brand,model,year) 
        self.fuel = fuel 
        self.door = door 
        self.price = price 
     
    def fuel_type(self): 
        print(f"The {self.brand} has imported {self.fuel} type car") 
     
    def num_door(self): 
        print(f"{self.model} has the {self.door} door") 
     
    def calc_tax(self): 
        if self.fuel.lower() == "petrol": 
            tax_rate = 0.10 
        elif self.fuel.lower() == "diesel": 
            tax_rate = 0.20 
        elif self.fuel.lower() == "CNG": 
            tax_rate = 0.15 
        elif self.fuel.lower() == "battery": 
            tax_rate = 0.05 
        else: 
            tax_rate = 0.18  
         
        tax_amount = self.price * tax_rate 
        print(f"Vehicle Tax : ₹{tax_amount:.2f} (Rate: {tax_rate*100}%)") 
 
car = Car("Toyata","Hydra",2025,"Petrol",6,2000) 
car.v_display() 
car.fuel_type() 
car.num_door() 
car.calc_tax()