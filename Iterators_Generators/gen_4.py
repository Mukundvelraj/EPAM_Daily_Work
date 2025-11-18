#Write a generator that yields numbers divisible by 3 from a list of numbers 

def gen_function(number): 
    for num in number: 
        if num % 3 == 0: 
            yield num 

value = [64, 34, 25, 5, 22, 11, 90, 12] 
for v in gen_function(value): 
    print(v,end=",") 