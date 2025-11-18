"""Write a program that takes a dictionary key from the user and handles KeyError if the key is missing.
"""

def value_pass(Value):
    try:
        print(f"{Value['a']}")
        print(f"{Value.keys()}")
        print(f"the not exiting value : {Value['c']}")
    except KeyError as E:
        return (f"The Key error : {E}")

Value = {'a':10,'b':15}
print(f"The Function returened {value_pass(Value)}")