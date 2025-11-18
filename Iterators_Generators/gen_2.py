#Write a generator function that yields the squares of numbers from 1 to 20 

def generator(start,last): 
    while start <= last: 
        value = start**2 
        yield value 
        start += 1 

for num in generator(1,20): 
    print(num,end=", ") 