#Write a function that takes *args and returns the sum of all numeric values. 
def function(*args): 
    tot =0 
    for value in args: 
        tot += value 
    return tot 
print(f"The Returned value : {function(10,10,10)}") 
