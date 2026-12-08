"""
Grocery Inventory and Sales Dataset 分析
資料來源: https://www.kaggle.com/datasets/salahuddinahmedshuvo/grocery-inventory-and-sales-dataset

功能:
1. 計算每個商品的總庫存價值 (庫存數量 x 單價)
2. 找出最暢銷的商品 (銷售量最高)
3. 計算打 9 折後的收入 (銷售量 x 單價 x 0.9)

使用方式:
    pip install pandas
    python grocery_analysis.py [CSV 檔案路徑]
"""

import sys
import pandas as pd

DEFAULT_CSV = "Grocery_Inventory_and_Sales_Dataset.csv"
DISCOUNT = 0.9


def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    # 欄位名稱去除前後空白
    df.columns = df.columns.str.strip()

    # Unit_Price 在原始資料中是像 "$4.50" 的字串，需轉成數字
    df["Unit_Price"] = (
        df["Unit_Price"].astype(str).str.replace(r"[$,]", "", regex=True).astype(float)
    )
    df["Stock_Quantity"] = pd.to_numeric(df["Stock_Quantity"], errors="coerce").fillna(0)
    df["Sales_Volume"] = pd.to_numeric(df["Sales_Volume"], errors="coerce").fillna(0)
    return df


def inventory_value(df: pd.DataFrame) -> pd.DataFrame:
    """1. 每個商品的總庫存價值"""
    df["Inventory_Value"] = df["Stock_Quantity"] * df["Unit_Price"]
    result = (
        df.groupby("Product_Name", as_index=False)["Inventory_Value"]
        .sum()
        .sort_values("Inventory_Value", ascending=False)
    )
    return result


def best_seller(df: pd.DataFrame) -> pd.Series:
    """2. 最暢銷商品 (依銷售量)"""
    sales = df.groupby("Product_Name", as_index=False)["Sales_Volume"].sum()
    return sales.loc[sales["Sales_Volume"].idxmax()]


def discounted_revenue(df: pd.DataFrame) -> pd.DataFrame:
    """3. 9 折後收入 (依商品加總)"""
    df["Revenue"] = df["Sales_Volume"] * df["Unit_Price"]
    df["Discounted_Revenue"] = df["Revenue"] * DISCOUNT
    return df.groupby("Product_Name", as_index=False)[
        ["Sales_Volume", "Revenue", "Discounted_Revenue"]
    ].sum()


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_CSV
    df = load_data(path)
    print(f"讀取資料: {path}，共 {len(df)} 筆\n")

    # 1. 總庫存價值
    inv = inventory_value(df)
    print("=== 1. 每個商品的總庫存價值 (前 10 名) ===")
    print(inv.head(10).to_string(index=False, float_format="{:,.2f}".format))
    print(f"\n全部商品總庫存價值: ${inv['Inventory_Value'].sum():,.2f}\n")
    inv.to_csv("inventory_value.csv", index=False)

    # 2. 最暢銷
    best = best_seller(df)
    print("=== 2. 最暢銷商品 ===")
    print(f"{best['Product_Name']}，銷售量: {int(best['Sales_Volume'])}\n")

    # 3. 9 折後收入
    rev = discounted_revenue(df)
    print("=== 3. 9 折後收入 (前 10 名) ===")
    print(
        rev.sort_values("Discounted_Revenue", ascending=False)
        .head(10)
        .to_string(index=False, float_format="{:,.2f}".format)
    )
    print(f"\n原始總收入:   ${rev['Revenue'].sum():,.2f}")
    print(f"9 折後總收入: ${rev['Discounted_Revenue'].sum():,.2f}")
    rev.to_csv("discounted_revenue.csv", index=False)

    print("\n結果已輸出: inventory_value.csv、discounted_revenue.csv")


if __name__ == "__main__":
    main()