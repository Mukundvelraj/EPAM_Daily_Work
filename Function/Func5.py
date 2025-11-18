"""Create a decorator function that measures the execution time of any function passed to it.
"""
import time

def calc_time(function):
    def inner_function(*args):
        start_time = time.time()
        print(f"The program starts at {start_time:.2f} seconds")
        result = function(*args)
        end_time = time.time()
        print(f"The Program end at {end_time:.2f} seconds")
        execution_time = end_time - start_time
        print(f"The Execution time {execution_time:.2f} seconds")
        return result
    return inner_function

@calc_time
def add(a,b):
    return a+b

@calc_time
def sub(a,b):
    return a-b

a =20
b = 10
print(add(a,b))
print(f"The sub value {sub(a,b)}")