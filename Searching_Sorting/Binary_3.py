 #Write a program to find the first and last occurrence of an element in a sorted array. 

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

count = (second_half - first_half) + 1 

print(f"The Total Count of the {target} value in the is {count}") 
print(f"First Occurance of {target} appears {first_half} in the list.") 
print(f"Second occurance of {target} appears at {second_half}.") 
print("Sorted List:", num) 