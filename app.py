# import pandas as pd

# # read data from csv file into a dataframe

# # Use read_excel for .xlsx files and 'r' to prevent the path error
# # df = pd.read_excel(r"C:\Users\Abeer-Ullah.Danish\OneDrive - Unilever\Desktop\Pandas\SampleSuperstore.xlsx")
# # print(df)
# df = pd.read_json(r"C:\Users\Abeer-Ullah.Danish\OneDrive - Unilever\Desktop\Pandas\sample_Data.json")  
# print(df)

import pandas as pd

df = pd.read_csv(r"C:\Users\Abeer-Ullah.Danish\OneDrive - Unilever\Desktop\Pandas\Output.csv")
# print(df.head())
# print(df.shape)
print(df.shape[0])