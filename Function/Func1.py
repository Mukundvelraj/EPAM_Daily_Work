"""Write a function that takes a list of 
integers and returns a dictionary containing counts of even and odd numbers"""

def even_odd(numb):
    result = {"even":[], "odd":[]}
    for i in range(0,len(numb)):
        if numb[i] % 2 == 0:
            result["even"].append(numb[i])
        else:
            result["odd"].append(numb[i])
    return result

list = [1,2,4,5,6,7,9,5]
print(even_odd(list))