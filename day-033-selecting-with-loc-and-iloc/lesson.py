"""Day 33: Selecting with loc and iloc (Data Analysis & Statistics)"""

import pandas as pd

df = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]}, index=["x", "y", "z"])
print(df.loc["y", "b"], df.iloc[0, 1])
print(df.loc["x":"y", ["a"]])
