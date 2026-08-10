# sample data frame 
import pandas as pd

data = {
    "Name": ["Abeer", "Ali", "Ahmed", "Sara", "Zara", "Taha", "Hina", "Omar", "Fatima", "Bilal"],
    "Age": [25, 30, 22, 28, 35, 29, 27, 32, 31, 26],        
    "Salary": [50000, 60000, 45000, 70000, 80000, 55000, 65000, 75000, 85000, 95000],
    "Performance Score": [85, 90, 78, 92, 88, 80, 95, 87, 91, 89]
}

df = pd.DataFrame(data)
print("Sample DataFrame:")
print(df)   

print("Name {single column return series : }")
name = df["Name"]
print(name)

subset = df[["Name","Age","Salary"]] 
print("Subset of DataFrame:")
print(subset)