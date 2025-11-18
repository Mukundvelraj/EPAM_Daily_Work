"""Generate a dictionary where keys are numbers from 1-10 and 
values are their factorials."""

def factorial(n):
    result = 1
    new_dict = {}
    if n < 0:
        print(f"The value of n should be greater than 0")
    else:
        for i in range(1,n+1):
            result = i * result
            new_dict[i] = result
        print(f"The Value of new dict = {new_dict}")

value = 10
factorial(value)

