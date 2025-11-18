import pandas as pd 

# Create DataFrame 
data = { 
    'Name': ['John', 'Sara', 'Tom', 'Lina'], 
    'Age': [25, None, 30, None], 
    'City': ['Chennai', 'Mumbai', None, 'Delhi'] 
} 
df = pd.DataFrame(data, index=['r1', 'r2', 'r3', 'r4']) 
print(" Original DataFrame:") 
print(df, "\n") 

# Fill missing values in Age column 
df['Age'] = df['Age'].fillna(24)
print(" After filling 'Age' NaN values with 24:") 
print(df, "\n") 

# Drop rows with any remaining NaN (like City) 
dropped_df = df.dropna() 
print(" After dropna():") 
print(dropped_df, "\n") 

# Update specific cell using .at[] 
df.at['r3', 'City'] = 'CBE' 
print(" Final Updated DataFrame:") 
print(df) 
