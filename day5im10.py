import numpy as np

import pandas as pd

df=pd.read_csv("superstore_orders.csv")
print(df)


print(df.columns)


import pandas as pd

df=pd.read_csv("superstore_orders.csv")
print(df)


print(df.columns)

extract=df[df["sales"]>1001]

print(extract)

extract = df.loc[df["profit"] > 1001, ["order_id", "status"]]
print(extract)

