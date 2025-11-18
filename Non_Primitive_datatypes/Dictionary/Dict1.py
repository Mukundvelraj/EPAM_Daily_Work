"""From a dictionary of student names and marks, 
create a new dictionary of students who scored above 50.
"""
Dict_value = {"Maths" : 45, "Science": 77, "English" : 82}

new_dict = {x:y for x,y in  Dict_value.items() if y > 50}
print(new_dict)

