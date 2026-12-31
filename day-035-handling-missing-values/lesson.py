"""Day 35: Handling Missing Values (Data Analysis & Statistics)"""

import numpy as np
import pandas as pd

df = pd.DataFrame({"x": [1, np.nan, 3], "y": ["a", None, "c"]})
print(df.isna().sum().to_dict())
print(df.fillna({"x": df.x.mean(), "y": "unknown"}))
print(df.dropna())
