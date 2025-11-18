"""Implement a Vector class with x and y coordinates. 
Overload __add__ and __sub__ methods to add and subtract vectors.
"""

class Vector:
    def __init__(self,x,y):
        self.x = x
        self.y = y

    def __add__(self,value):
        self.value = value
        return Vector(self.x + self.value, self.y + self.value)

    def __str__(self):
        return f"The Vector addition value : Vector({self.x},{self.y})"   

    def __sub__(self,value):
        return Vector(self.x - self.value, self.y - self.value)

    def __str__(self):
        return f"The Vector Sub value : Vector({self.x},{self.y})" 

Obj = Vector(5,10)
Obj1 = Vector(101,59)

print(Obj + 5)
print(Obj1 + 10)
print(Obj-2)
print(Obj1-10)