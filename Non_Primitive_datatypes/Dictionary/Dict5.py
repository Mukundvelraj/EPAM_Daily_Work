keys = ['name', 'age', 'city'] 
values = ['John', 25, 'Chennai'] 
user_info = {keys[i]: values[i] for i in range(len(keys))} 
print("User information : ",user_info) 
print(" ")

emp = {'A101': 'John', 'A102': 'Sara', 'A103': 'Maya'} 
emp_swapped = {v: k for k, v in emp.items()} 
print("Employee swapped :",emp_swapped)
print(" ")

salary = {'John': 45000, 'Sara': 60000, 'Raj': 52000, 'Maya': 48000} 
high_salary = {k: v for k, v in salary.items() if v > 50000} 
print("Orderby salary : ",high_salary)
print(" ")