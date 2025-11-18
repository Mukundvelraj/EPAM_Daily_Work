#From a list of tuples (name, age), extract only the names of people older than 25 

values = [('Mukund',22),('Rajes',33),('Ram',27)] 
new_list = [(name,age) for name,age in values if age > 25] 
print(new_list) 
