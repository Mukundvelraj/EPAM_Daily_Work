import pandas as pd 
# DataFrame 1 
df1 = pd.DataFrame({ 
    'Emp_ID': [101, 102, 103], 
    'Name': ['John', 'Sara', 'Tom'] 
}) 

# DataFrame 2 
df2 = pd.DataFrame({ 
    'Emp_ID': [101, 102, 104], 
    'Salary': [50000, 60000, 55000] 
}) 
inner_df = pd.merge(df1,df2, on='Emp_ID',how='inner') 
print(inner_df,"\n") 

left_join = pd.merge(df1,df2,on='Emp_ID',how = 'left') 
print(left_join,"\n") 

outer_join = pd.merge(df1,df2,on ='Emp_ID', how= 'outer') 
print(outer_join,"\n") 

right_join = pd.merge(df1,df2,on='Emp_ID',how = 'right') 
print(right_join,"\n") 

ddf1 =pd.DataFrame({'Name': ['John', 'Sara', 'Tom']}, index=[101, 102, 103],) 
ddf2 = pd.DataFrame({'Salary': [50000, 60000, 55000]}, index=[101, 102, 104]) 

merge_join = ddf1.join(ddf2,how ='outer') 
print(merge_join) 