import pandas as pd

data = {

    "Student_Name": "Abeer Ullah Danish ",
    "Age": 25,
    "Marks": 85,    
    "Grade": "A"
}
df = pd.DataFrame([data])
filtered_data = df[df["Marks"]>80]
print(filtered_data)
print(df)
print("the column of data is ",df.columns)
print("The rows of data is",df.shape[0])
