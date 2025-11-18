#["mobile", "laptop", "mobile", "headset", "laptop", "mobile"] 
#Output → {'mobile': 3, 'laptop': 2, 'headset': 1} 

list_1=["mobile", "laptop", "mobile", "headset", "laptop", "mobile"] 
dict_new = {} 
for item in list_1: 
    if item in dict_new: 
        dict_new[item] += 1 
    else: 
        dict_new[item] = 1 
print(dict_new)