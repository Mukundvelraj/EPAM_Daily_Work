#Modify Binary Search to count how many times a number occurs in a sorted list. 

def first_count(num,target): 
    left =0 
    right =  len(num) - 1 
    while left <= right: 
        mid = (left + right) // 2 
        if target == num[mid]: 
            result = mid 
            right = mid -1 
        elif target > num[mid]: 
            left = mid +1 
        else: 
            right = mid -1 
    return result 

def second_count(num,target): 
    left = 0 
    right =  len(num) - 1 
    while left <= right: 
        mid = (left + right) // 2 
        if target == num[mid]: 
            result = mid 
            left = mid +1 
        elif target > num[mid]: 
            left = mid +1 
        else: 
            right = mid -1 
    return result 

num1 = [22, 34, 25, 5, 22, 11, 22, 12] 
num = sorted(num1) 
target = 22
first_half = first_count(num,target) 
second_half = second_count(num,target) 


if first_half and second_half != -1: 
    count = (second_half - first_half) + 1 
    print(f"{target} appears {count} times in the list.") 
else: 
    print(f"{target} not found in the list.") 

print("Sorted List:", num) 