import pandas as pd
from pandas.core.interchange import dataframe

data= pd.read_csv("C:\\Users\\BT13657\\Downloads\\Sheet3.csv",encoding="utf-8")
# print(data.head())
all = data[['模式','表名']]



for index, row in all.iterrows():
    print(row)