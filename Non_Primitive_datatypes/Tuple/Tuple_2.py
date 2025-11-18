# Generate a tuple containing the first letters of all words in a sentence. 

input_1 = "The python is the best for programing" 
tup = tuple(word[0] for word in input_1.split()) 
print(tup) 