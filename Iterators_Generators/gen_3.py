#Implement a generator function that yields Fibonacci numbers up to n. 

def generator(n): 
    a = 0 
    b = 1 
    for i in range(n+1): 
        yield a 
        a,b = b, a+b 

value = generator(10) 
for v in value:
    print(v,end=", ") 