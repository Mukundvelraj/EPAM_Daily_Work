#Replace all negative numbers in a list with 0 using comprehension. 

number = [1,-2,-4,56,-77,-9] 
new_list = [i if i > 0 else 0 for i in number] 
print(new_list) 
