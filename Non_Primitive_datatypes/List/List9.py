#Generate all combinations of letters from two given strings. 

input_1 = "AB" 
input_2 = "CD" 
new_list = [a + b for a in input_1 for b in input_2] 
print(new_list) 
