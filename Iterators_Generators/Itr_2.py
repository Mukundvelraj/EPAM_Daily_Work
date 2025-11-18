#Write a program to implement your own iterator class for a list of names 
#Create an iterator that can iterate in reverse over a given string. 


class Rev_str: 
    def __init__(self,data): 
        self.data = data 
        self.index = len(data) -1 

    def __iter__(self): 
        return self 
    
    def __next__(self): 
        if self.index >= 0: 
            charc = self.data[self.index] 
            self.index -= 1 
            return charc 
        else: 
            raise StopIteration 
 

words = "Python Program" 
r_words = Rev_str(words)

for ch in r_words: 
    print(ch,end="") 