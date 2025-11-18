"""Implement a recursive function to calculate the sum of digits of a number."""

def function(value):
    temp = value
    if value == 0:
        return 0
    else:
        return (temp % 10) + function(temp // 10)

number = 567
print(function(number))