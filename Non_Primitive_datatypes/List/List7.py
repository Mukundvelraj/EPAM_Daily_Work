#Flatten a 2D list (list of lists) into a single list using list comprehension. 
 
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]] 
list_new = [num for row in matrix for num in row] 
print(list_new) 