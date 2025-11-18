"""Write a function 
that takes a list of numbers and a target sum, returning all pairs that add up to the target.
"""

def target_sum(paris,target_value):
    pair_tuple = []
    for i in range(0,len(paris)):
        for j in range(i+1,len(paris)):
            if paris[i] + paris[j] == target_value:
                pair_tuple.append((paris[i],paris[j]))
    return pair_tuple

value_list = [1,2,2,3,4,6]
target_value = 4
print(target_sum(value_list,target_value))

