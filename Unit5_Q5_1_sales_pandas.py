# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 5 | Question: 5.1
import pandas as pd
import numpy as np

data = {
    "Order_ID": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 1, 5],
    "Date": ["2026-01-01"] * 17,
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West", "North",
               None, "East", "West", "North", "South", "East", "North", "North"],
    "Category": ["Tech", "Tech", "Cloth", "Cloth", "Food", "Food", "Tech", "Cloth", "Food",
                 "Tech", "Cloth", "Food", "Tech", "Cloth", "Food", "Tech", "Food"],
    "Product": ["Laptop", "Phone", "Shirt", "Jeans", "Rice", "Oil", "Tablet", "Shoes", "Sugar",
                "TV", "Cap", "Tea", "Mouse", "Belt", "Salt", "Laptop", "Rice"],
    "Units_Sold": [3, 5, 10, np.nan, 20, 15, 4, 6, 25, 2, 8, 12, 9, 7, 30, 3, 20],
    "Unit_Price": [50000, 20000, 800, 1500, 60, 150, np.nan, 2000, 45, 40000, 300, 250, 500, 400, 20, 50000, 60],
}
df = pd.DataFrame(data)
# keep the Order_ID 1 & 5 duplicates exactly same
df.loc[15, ["Region", "Category", "Product", "Units_Sold", "Unit_Price"]] = df.loc[0, ["Region", "Category", "Product", "Units_Sold", "Unit_Price"]].values
df.loc[16, ["Region", "Category", "Product", "Units_Sold", "Unit_Price"]] = df.loc[4, ["Region", "Category", "Product", "Units_Sold", "Unit_Price"]].values

print("Missing values:\n", df.isnull().sum())
print("Duplicates:", df.duplicated().sum())

df = df.drop_duplicates()                                    # remove duplicates
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]      # series arithmetic
print("\nCleaned data:\n", df)

print("\nOrders with Total_Sales > 50000 (loc):")
print(df.loc[df["Total_Sales"] > 50000, ["Order_ID", "Product", "Total_Sales"]])
print("\nFirst 3 rows (iloc):\n", df.iloc[:3])

print("\nBy Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nBy Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:\n", df.describe())
