import pandas as pd

data = {
    "Name":["Rana", "Ali", "Ahmed    ", "Sara", "Zara", "Taha", "Hina", "Omar", "Fatima", "Bilal"],
    "Age":[25, 30, 22, 28, 35, 29, 27, 32, 31, 26],
    "Salary":[50000, 60000, 45000, 70000, 80000, 55000, 65000, 75000, 85000, 95000]
}

df = pd.DataFrame(data)
print(df)


# df.drop(columns = ["column_name"] ,inplace = True)

print("Modified DataFrame after removing the 'Age' column:")
df.drop(columns = ["Age"], inplace = True)
print(df)