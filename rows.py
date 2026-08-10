# head ()
# tails ()
# head(5) first 5 row
# tails(5) last 5 row if we cannot pass 5 
# then wo humay default 5 rows dei

import pandas as pd 
df = pd.read_json(r"C:\Users\Abeer-Ullah.Danish\OneDrive - Unilever\Desktop\Pandas\sample_Data.json")   
# print('First 10 rows:')
print(df.head())

# print('Last 10 rows:')
print(df.tail())