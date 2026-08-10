# 1- How big is yiur dataset ?
# 2- what are names of columns in your dataset ??

# shape and column 
# .shape shows the size: (rows, columns). Use it to check how much data you have.

# .columns lists all header names. Use it to see what fields exist and avoid typos.


import pandas as pd

data = {
    "Name": ["Abeer", "Ali", "Ahmed", "Sara", "Zara", "Taha", "Hina", "Omar", "Fatima", "Bilal"],
    "Age": [25, 30, 22, 28, 35, 29, 27, 32, 31, 26],        
    "Salary": [50000, 60000, 45000, 70000, 80000, 55000, 65000, 75000, 85000, 95000],
    "Performance Score": [85, 90, 78, 92, 88, 80, 95, 87, 91, 89]
}

df = pd.DataFrame(data)
print(f"Shape of DataFrame: {df.shape}")
print(f"Columns in DataFrame: {df.columns}")