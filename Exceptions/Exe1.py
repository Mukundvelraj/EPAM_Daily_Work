"""Write a program that takes user input for numbers and raises a ValueError if the input is negative.
"""

try:
    a = int(input("Enter the positive value : "))
    if a < 0:
        raise ValueError("The Value is Negative")
    b = int(input("Enter the positive value : "))
    if b < 0:
        raise ValueError("The Value is Negative")    
    Tot = a + b
    print(Tot)
except Exception as e:
    print(f"The Exception issue : {e}")
    
