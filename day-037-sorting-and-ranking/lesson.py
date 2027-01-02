"""Day 37: Sorting and Ranking (Data Analysis & Statistics)"""

import pandas as pd

df = pd.DataFrame({"name": list("ABCD"), "score": [88, 92, 88, 75]})
print(df.sort_values("score", ascending=False))
df["rank"] = df.score.rank(ascending=False, method="min")
print(df)
