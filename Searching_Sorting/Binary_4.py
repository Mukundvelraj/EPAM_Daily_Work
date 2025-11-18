#Write a program to search a student record by roll number using Binary Search. 

def find_student(students,target_roll): 
    found = False 
    left = 0 
    right = len(students) - 1 
    while left <= right: 
        mid = (left + right) // 2 
        if target_roll == students[mid][0]: 
            return students[mid],True 
        elif target_roll > students[mid][0]: 
            left = mid + 1 
        else: 
            right = mid + 1 
    return None,False  

students = [ 
    (101, "Arun", 85), 
    (103, "Mukund", 90), 
    (104, "Divya", 78), 
    (105, "Ravi", 88), 
    (106, "Karthik", 92) 
]  
target_roll = 105 
result,found = find_student(students,target_roll) 

if found is True: 
    print(f"The {target_roll} roll num is present in the list Name {result[1]} & " 
    f"score {result[2]} ") 
else:
    print(f"The {target_roll} roll number is not present in this class") 