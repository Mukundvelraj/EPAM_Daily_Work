import pandas as pd 

#Create a DataFrame 
data = { 
    'Name': ['John', 'Sara', 'Mike', 'Lina', 'Tom'], 
    'Age': [25, 30, 28, 35, 40], 
    'City': ['Chennai', 'Mumbai', 'Delhi', 'Kolkata', 'Bangalore'] 
} 
df = pd.DataFrame(data, index=[f"r{i}" for i in range(1, len(data['Name']) + 1)]) 
print(df)