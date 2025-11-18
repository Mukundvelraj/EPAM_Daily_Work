#Implement Insertion Sort and count how many shifts are made during sorting. 
a = [64, 34, 25, 5, 22, 11, 90, 12] 
count = 0 
for i in range(1, len(a)): 
    for j in range(i, 0, -1): 
        if a[j] < a[j - 1]: 
            count += 1 
            a[j], a[j - 1] = a[j - 1], a[j] 
        else: 
            break 
 
for i in range(len(a)): 
    print(a[i], end=" ") 
print(f"\nThe total num of swap count {count}") 


 

