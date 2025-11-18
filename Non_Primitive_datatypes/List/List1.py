"""Given a list of numbers, use comprehension to create a list of squares of even numbers only.
"""

List_value = [2,7,16,55,67,24]
new_list = [x**2 for x in List_value if x % 2 == 0]
print(new_list)
