"""
 You are testing the performance of your API automation scripts. Write a decorator 
measure_time that measures how long a function takes to run and prints the execution 
time. """
 
import time 
 
def measure_time(function): 
    def wrapper(*args, **kwargs): 
        start_time = time.time() 
        result = function(*args, **kwargs) 
        print(f"{function.__name__} reuslt = {result}") 
        end_time = time.time() 
        duration = end_time - start_time 
        print(f"Execution time: {duration:.4f}") 
    return wrapper 
     
@measure_time 
def get_user(): 
    time.sleep(1.2) 
    return f"Retrived the User" 
 
@measure_time 
def post_user(): 
    time.sleep(2.5) 
    return f"Created the user" 
     
get_user() 
post_user()