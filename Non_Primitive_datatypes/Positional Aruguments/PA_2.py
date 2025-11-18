#Create a function that accepts any number of strings using *args and prints their lengths. 
def function(*args): 
    for word in args: 
        print(f"the {word} & the length of the word {len(word)}") 
function("Mukund","Rajes") 