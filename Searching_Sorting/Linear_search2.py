#Implement a function to search for a string in a list of strings using Linear Search 

str_value = "Hi boss I'm from Chennai" 
target = "boss" 
found = False 
words = str_value.split() 
print(words) 

for i in range(len(words)): 
    if target == words[i]: 
        found = True 
        break 

if found: 
    print(f"The {target} word is found at {i} position") 
else: 
    print(f"The word not found") 
