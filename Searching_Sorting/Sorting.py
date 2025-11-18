#Write a program to sort a list of tuples based on the second value in each tuple. 

data = [(1, 5), (2, 2), (3, 8), (4, 1)] 
n = len(data) 
for i in range(n): 
    for j in range(0, n-i-1): 
        if data[j][1] > data[j+1][1]: 
            data[j], data[j+1] = data[j+1], data[j] 
 
print(f"Sorted by second value: {data}")