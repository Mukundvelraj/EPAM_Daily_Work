#Create a generator that yields the first 10 even numbers. 

def generator(start,last): 
    while start <= last: 
        if start % 2 == 0: 
            yield start 
        start += 1 

for num in generator(1,20):
    print(num,end =" ") 