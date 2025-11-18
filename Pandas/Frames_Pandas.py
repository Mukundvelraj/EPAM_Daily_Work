import pandas as pd 
#Create a DataFrame 
data = { 
    'Name': ['John', 'Sara', 'Mike', 'Lina', 'Tom'], 
    'Age': [25, 30, 28, 35, 40], 
    'City': ['Chennai', 'Mumbai', 'Delhi', 'Kolkata', 'Bangalore'] 
} 
df = pd.DataFrame(data, index=[f"r{i}" for i in range(1, len(data['Name']) + 1)]) 
#Create a Series 
dataset = [10, 2, 3, 4, 56, 7] 
values = ['a', 'b', 'c', 'd', 'e', 'f'] 
s = pd.Series(data=dataset, index=values) 
new_s = s.sum() 
print("The total : ",new_s) 
df['Name_Length'] = df['Name'].apply(len) 
print(df) 

# SERIES OPERATIONS 
print(" Series:") 
print(s) 
print("\n Series values greater than 5:") 
print(s[s > 5]) 

# DATAFRAME OPERATIONS 
print("\n Check if City is in ['Chennai', 'Mumbai', 'CBE']:") 
print(df['City'].isin(['Chennai', 'Mumbai', 'CBE'])) 
print("\n Rows where Name contains 'Jo':") 
print(df[df['Name'].str.contains('Jo')]) 
print("\n Using iloc - Select Age column (index 1) for first 4 rows:") 
print(df.iloc[0:4, 1]) 
print("\n Full DataFrame:") 
print(df) 

print("\n" + "*" * 50) 

print("\n Select single row by label (loc['r1']):") 
print(df.loc['r1']) 
print("\n" + "*" * 50) 
print("\n Select range of rows (r1 to r3) and 'Age' column:") 
print(df.loc['r1':'r3', 'Age']) 
print("\n" + "*" * 50) 
print("\n Rows where Age < 26:") 
print(df.loc[df['Age'] < 26]) 
