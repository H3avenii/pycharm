import numpy as np
import pandas as pd

# 1. 讀取從 Kaggle 下載的 CSV 檔案（請替換為實際檔名）
df = pd.read_csv("grocery_inventory_and_sales.csv")

# 依實際 CSV 欄位名稱調整以下變數
product_names = df["Product_Name"].to_numpy()
stock_qty = df["Stock_Quantity"].to_numpy()
unit_price = df["Unit_Price"].to_numpy()
units_sold = df["Units_Sold"].to_numpy()

# 需求 1：計算每個商品的總庫存價值（庫存數量 * 單價）
total_inventory_value = stock_qty * unit_price
df["Total_Inventory_Value"] = total_inventory_value

# 需求 2：找出最暢銷的商品（銷量最高的索引）
best_seller_idx = np.argmax(units_sold)
print("最暢銷商品:", product_names[best_seller_idx], "銷量:", units_sold[best_seller_idx])

# 需求 3：計算 9 折後的收入（原收入 * 0.9，若資料中已有營收欄位可直接用該欄位）
revenue = units_sold * unit_price
discounted_revenue = revenue * 0.9
df["Discounted_Revenue_90"] = discounted_revenue

print(df[["Product_Name", "Total_Inventory_Value", "Discounted_Revenue_90"]].head())