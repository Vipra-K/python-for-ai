import pandas as pd
import json
import os
from helpers import calculate_total, format_currency

df=pd.read_csv('data/sales.csv')

totals[] 

for index,row in df.iterrows():
    total=calculate_total(row['quantity'],row['price'])
    totals.append(total)

print(df)

os.makedirs('output', exist_ok=True)

df.to_json('output/sales.json', orient='records', lines=True)

df.to_excel('output/sales.xlsx', index=False)

df.to_csv('output/sales.csv', index=False)
type(df)