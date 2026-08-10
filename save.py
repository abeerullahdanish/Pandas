import pandas as pd

data = {
    "Name":['Abeer',"Ullah","Danish"],
    "Age":[25,26,27],
    "City":['Lahore',"Karachi","Islamabad"]
    }
df = pd.DataFrame(data)
print(df)

df.to_csv('Output.csv',index=False)
df.to_excel('Output.xlsx',index=False)
df.to_json('Output.json',index=False)