#Extract only numeric values from a mixed list containing both strings and integers. 

input_1 = ['Mukund',232,455,'Jeo'] 
list_new = [i for i in input_1 if isinstance(i,int)] 
print("Extract only numeric values from a mixed list containing both strings and integers. ", list_new) 
print("  ")
#Given a list of words, create a new list containing only palindromic words. 

list_words = ['MADAM',"GARDAN","PAAP","LOL","DAD"] 
new_list_1 = [word for word in list_words if word[::-1] == word] 
print("create a new list containing only palindromic words", new_list_1) 
print("  ")

#Generate a list of prime numbers between 1 and 50 using list comprehension and conditions 

value = [num for num in range(2,51) if all(num % i !=0 for i in range(2,int(num**0.5)+1))] 
print("Generate a list of prime numbers between 1 and 50 using list comprehension and conditions : ", value) 
print("  ")


#Given a sentence, create a list of words that start with a vowel 

words = "Hello am I, in Europe using Old Phone" 
vowels = ['a','A','e','E','i','I','o','O','u','U'] 
new_words = [word for word in words.split() if word[0] in vowels] 
print("create a list of words that start with a vowel : ",new_words) 
print("  ")


#From a list of student scores, create a list of grades ('Pass' if score ≥ 50 else 'Fail'). 

Student_list = [('Mukund',88),('Ramesh',66),('Ishwaran',45)] 
grade_list = [(name,"pass") if mark >= 50 else (name, "Fail") for name,mark in Student_list] 
print("create a list of grades ('Pass' if score ≥ 50 else 'Fail') :",grade_list) 
print("  ")

#From a string, extract all unique characters (no duplicates) using list comprehension. 
 
words = "the program has the best way to write" 
new_list_words = [ch for ch in words if ch != ' ' and words.count(ch) == 1] 
print("extract all unique characters (no duplicates) : ", new_list_words) 
print("  ")
