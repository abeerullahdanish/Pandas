# sample data frame 
import pandas as pd

data = {
    "Name": ["Abeer", "Ali", "Ahmed", "Sara", "Zara", "Taha", "Hina", "Omar", "Fatima", "Bilal"],
    "Age": [25, 30, 22, 28, 35, 29, 27, 32, 31, 26],        
    "Salary": [50000, 60000, 45000, 70000, 80000, 55000, 65000, 75000, 85000, 95000],
    "Performance Score": [85, 90, 78, 92, 88, 80, 95, 87, 91, 89]
}

df = pd.DataFrame(data)
high_salary = df[df['Salary']>5000]
print("Employe with salary greater than 50000:")
print(high_salary)

print("Filtering rows greater than 50k")

filtered = df[(df['Salary']>50000) & (df['Age']>30)]
print("Filtered DataFrame:")
print(filtered)



new = df[(df['Age'] > 30) | (df['Performance Score'] > 77)]
print("New DataFrame with Age greater than 30 or Performance Score greater than 77:")
print(new)