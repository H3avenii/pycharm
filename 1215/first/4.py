import pandas as pd

a = pd.Series([10, 20],index=["A", "B"])

print(a.to_dict())