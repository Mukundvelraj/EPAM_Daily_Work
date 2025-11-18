#Create a tuple of squares of even numbers from 1 to 10. 
tup = tuple(x**2 for x in range(1,10+1) if x % 2 ==0) 
print(tup) 
