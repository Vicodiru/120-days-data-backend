"""Day 31: DataFrame Basics (Data Analysis & Statistics)"""

import pandas as pd

df = pd.DataFrame({"name": ["Ada", "Alan", "Grace"], "age": [36, 41, 45], "city": ["Lagos", "Accra", "Lagos"]})
print(df)
print(df.shape, df.dtypes.to_dict())
print(df["age"].mean())
