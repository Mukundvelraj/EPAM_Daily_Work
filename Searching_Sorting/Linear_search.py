#Write a program to find an element in a list using Linear Search 

value = [64, 34, 25, 5, 22, 11, 90, 12] 
key = 11 
found = False 
for i in range(0,len(value)): 
    if key == value[i]: 
        found = True 
        break 
if found is True: 
    print(f"The value {key} is found at {i}th index position") 
else: 
    print(f"The Value is not found") 