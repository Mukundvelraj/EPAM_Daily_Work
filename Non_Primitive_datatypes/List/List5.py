#Extract all vowels from a given string using list comprehension. 
 
input_1 = "The Program Python has the Minimum Frameworks" 
vowels = ['a','e','i','o','u','A','I','O','E','U'] 
list_new = [i for i in input_1 if i in vowels]
print(list_new) 
