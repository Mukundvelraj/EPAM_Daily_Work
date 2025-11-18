 #Write a function that uses **kwargs to print all the key–value pairs passed to it. 
def function(**kwargs): 
    for key,value in kwargs.items(): 
        print(f"Name {key} & location {value}") 
        
students =[{"Mukund":"CBE"},{"Hari":"CHENNAI"}]  
for student in students: 
    function(**student) 