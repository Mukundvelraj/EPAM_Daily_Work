#Generate a dictionary where keys are numbers and values are "Even" or "Odd". 

new_dict = {x: ('Odd' if x % 2 != 0 else'Even') for x in range(1,11)} 
print(f"dictionary where keys are numbers and values are Even or Odd, {new_dict}") 
print("\n")

#Given a dictionary of products and prices, create a new dictionary with prices after a 10% discount. 

products = {"watch":1500,"Shoe":2000,"Laptop":10000} 
new_dict = {product:price*0.10 for product,price in products.items()} 
print(new_dict) 
print("\n")

#From a dictionary of student marks, extract only students who scored more than 75. 
student_mark = {"Jeo":88,"Abiseck":98,"Ramesh":45,"Akila":55} 
student_pass = {key:value for key,value in student_mark.items() if value > 75} 
print("\n" "extract only students who scored more than 75" "\n ", student_pass) 
print("\n")


#Create a nested dictionary of squares and cubes for numbers 1–5. 
new_dict_1 = {x:{"Square":x**2,"Cube":x**3} for x in range(1,6)} 
print("nested dictionary of squares and cubes for numbers 1–5. ",new_dict_1) 
print("\n")


#From a sentence, create a dictionary mapping each word to its count. 
words= "The Name has The power" 
new_word = {word : words.count(word) for word in words.split()} 
print("create a dictionary mapping each word to its count. ", new_word)
print("\n")


 #Combine two dictionaries into one using comprehension 
first = {"watch":1500,"Shoe":2000,"Laptop":10000} 
second = {"Jeo":88,"Abiseck":98,"Ramesh":45,"Akila":55} 
combined_dict = {key:value for kv in (first,second) for key,value in kv.items()} 
print("Combine two dictionaries into one using comprehension ", combined_dict) 
print("\n")



 