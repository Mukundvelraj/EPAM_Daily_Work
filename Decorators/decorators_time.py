"""You are building a banking application where every transaction (deposit or 
withdrawal) should be logged automatically. Write a decorator called log_transaction 
that prints the function name and timestamp whenever any transaction function is 
executed. """

import time 
def log_transcation(function): 
    def inner_function(): 
        start_time = time.strftime("%H:%M:%S") 
         
        print(f"Function name : {function.__name__}") 
        print(f"The start time {start_time}") 
         
        result = function() 
        print(f"The function : {result}") 
         
        end_time = time.strftime("%H:%M:%S") 
        print(f"The end time : {end_time}") 
    return inner_function 
 
         
@log_transcation 
def deposit():
    return "The Amount has been deposited" 
@log_transcation 
def withdrwal():
    return "The Amount withdrwal" 

deposit() 
withdrwal()