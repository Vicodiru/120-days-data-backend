"""Day 34: Filtering Rows (Data Analysis & Statistics)"""

import pandas as pd

df = pd.DataFrame({"city": ["Lagos", "Accra", "Lagos", "Nairobi"], "sales": [100, 80, 150, 60]})
print(df[df.sales > 70])
print(df.query("city == 'Lagos' and sales > 120"))
print(df[df.city.isin(["Accra", "Nairobi"])])
