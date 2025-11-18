"""Use a comprehension to flatten a nested list like [[1,2],[3,4],[5]] into [1,2,3,4,5].
"""

list_value = [[1,2],[3,4],[5]]
new_list = []
for i in list_value:
    for j in i:
        new_list.append(j)
print(f"The New list : {new_list}")
