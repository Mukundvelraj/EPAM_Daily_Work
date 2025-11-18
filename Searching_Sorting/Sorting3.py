words = ["banana", "apple", "cherry", "date", "fig", "elderberry"] 
n = len(words) 
for i in range(n): 
    min_index = i 
    for j in range(i + 1, n): 
        if words[j].lower() < words[min_index].lower(): 
            min_index = j 
            words[i], words[min_index] = words[min_index], words[i] 
print("sorted words:", words) 