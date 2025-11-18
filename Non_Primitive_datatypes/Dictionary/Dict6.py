#Given a string, create a dictionary with each character as a key and its frequency as a value. 

words = "Python Program" 
new_dict = {ch:words.count(ch) for ch in words if ch != " "} 
print(new_dict) 