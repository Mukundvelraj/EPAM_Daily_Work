#Implement Binary Search to find the index of a given number in a sorted list. 

value = [64, 34, 25, 5, 22, 11, 90, 12] 
sorted_value = sorted(value) 
target = 12 
Found = False
left = 0 
right = len(sorted_value) - 1 
while left <= right: 
    mid = (left+right) // 2 
    if target == sorted_value[mid]: 
        Found = True
        break 
    elif target > sorted_value[mid]: 
        left = mid + 1 
    else: 
        right = mid -1 
if Found: 
    print(sorted_value) 

    print(f"The value {target} is found at {mid}nd index position") 
else: 
    print(f"The Value is not found") 