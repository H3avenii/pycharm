import pandas as pd

# 方法 1：用「字典」建立 DataFrame
data_dict = {
    "Product": ["Apple", "Banana", "Orange", "Mango", "Grape", "Guava"],
    "Price": [30, 20, 25, 60, 45, 35],
    "Sales": [100, 150, 80, 60, 90, 54],
}
df_dict = pd.DataFrame(data_dict)

# 方法 2：用「列表（子列表）」建立 DataFrame，每個子列表是一筆資料
data_list = [
    ["Apple", 30, 100],
    ["Banana", 20, 150],
    ["Orange", 25, 80],
    ["Mango", 60, 60],
    ["Grape", 45, 90],
    ["Guava", 35, 54],
]
df_list = pd.DataFrame(data_list, columns=["Product", "Price", "Sales"])

# 觀察前 5 筆（字典建立的 DataFrame）
print(df_dict.head())

# 觀察後 5 筆（列表建立的 DataFrame）
print(df_list.tail())

# 數值欄位的統計資訊，四捨五入到小數點後 2 位
stats = df_dict.describe().round(2)
print(stats)

# 將統計資訊存檔
stats.to_csv("0520_stock2.csv")
