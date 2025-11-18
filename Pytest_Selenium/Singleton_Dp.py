#Singleton Design pattern 
 
class Single: 
    _instance = None 
    _initialized = False
    
    def __new__(cls,name,age): 
            if cls._instance is None: 
                cls._instance = super().__new__(cls) 
            return cls._instance 

    def __init__(self,name,age):
         if not self._initialized:
            self.name = name
            self.age = age
            Single._initialized = True

s1 = Single("Mukund",22) 
s2 = Single("Rahes",33) 

print(s1 is s2) 
print(s1.name) 
print(s2.name) 
