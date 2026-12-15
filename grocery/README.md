# Grocery Inventory and Sales 分析

使用 Kaggle 資料集 [Grocery Inventory and Sales Dataset](https://www.kaggle.com/datasets/salahuddinahmedshuvo/grocery-inventory-and-sales-dataset) 完成以下分析：

1. **每個商品的總庫存價值**：`Stock_Quantity × Unit_Price`
2. **最暢銷商品**：`Sales_Volume` 最高的商品
3. **9 折後的收入**：`Sales_Volume × Unit_Price × 0.9`

## 執行方式

```bash
pip install pandas
python grocery_analysis.py Grocery_Inventory_and_Sales_Dataset.csv
```

## 輸出

- 終端機印出三項分析結果（執行結果已存成 [`output.txt`](output.txt)）
- `inventory_value.csv`：每個商品的總庫存價值
- `discounted_revenue.csv`：每個商品的原始收入與 9 折後收入

## 檔案說明

| 檔案 | 說明 |
|---|---|
| `grocery_analysis.py` | 分析程式 |
| `Grocery_Inventory_and_Sales_Dataset.csv` | Kaggle 原始資料 |
