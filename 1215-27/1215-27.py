import pandas as pd

# 1. 用 list 建立 stock1
stock1 = pd.Series([120, 80, None, 60, 95, None, 110])

# 2. 加入商品名稱當索引，建立 stock2
fruits = ["Apple", "Banana", "Orange", "Mango", "Grape", "Peach", "Melon"]
stock2 = pd.Series(stock1.values, index=fruits)

# 3. 將 stock2 轉為字典 stock3
stock3 = stock2.to_dict()

# 4. 輸出結果
print("stock1")
print(stock1)
print()

print("stock2")
print(stock2)
print()

print("stock3")
print(stock3)
print()

print("Banana 庫存：", stock2["Banana"])
print()

print("缺失值檢查：")
print(stock2.isnull())
print()

print("缺失值數量：", stock2.isnull().sum())

# 5. 把 stock2 存檔
stock2.to_csv("0520_stock1.csv")
