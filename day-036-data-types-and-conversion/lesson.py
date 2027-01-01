"""Day 36: Data Types and Conversion (Data Analysis & Statistics)"""

import pandas as pd

df = pd.DataFrame({"qty": ["1", "2", "x"], "day": ["2026-01-01", "2026-01-02", "bad"]})
df["qty"] = pd.to_numeric(df.qty, errors="coerce")
df["day"] = pd.to_datetime(df.day, errors="coerce")
print(df, df.dtypes, sep="\n")
