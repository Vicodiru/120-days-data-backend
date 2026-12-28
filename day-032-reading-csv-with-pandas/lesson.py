"""Day 32: Reading CSV with pandas (Data Analysis & Statistics)"""

import io

import pandas as pd

raw = "id,product,price\n1,Pen,1.5\n2,Book,12\n3,Bag,30\n"
df = pd.read_csv(io.StringIO(raw), index_col="id")
print(df.head(2))
print(df.describe())
