import pandas as pd 
data = {
    "Name":["Abeer", "Ali", "Ahmed", "Sara", "Zara", "Taha", "Hina", "Omar", "Fatima", "Bilal"],
    "Age":[25, 30, 22, 28, 35,      29, 27, 32, 31, 26],
    "Salary":[50000, 60000, 45000, 70000,               
        80000, 55000, 65000, 75000, 85000, 95000],
    "Performance Score":[85, 90, 78, 92, 88, 80, 95, 87, 91, 89]            
}
df= pd.DataFrame(data)
# for addinf new columns 
# square bracket df["Coumn name"] = some data 
print(df)

df["Bonus"] = df["Salary"] * 0.1
print(df)

# usinf inert method 
# df.insert(location, column_name, data)


df.insert(0,"Employee_ID",[101, 102, 103, 104, 105, 106, 107, 108, 109, 110])
print(df)