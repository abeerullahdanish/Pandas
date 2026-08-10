import pandas as pd

# df = pd.read_json(r"C:\Users\Abeer-Ullah.Danish\OneDrive - Unilever\Desktop\Pandas\sample_Data.json")   
df = pd.read_csv(r"C:\Users\Abeer-Ullah.Danish\OneDrive - Unilever\Desktop\Pandas\Output.csv")
print('Displaying the information of the DataFrame: ')
print(df.info())