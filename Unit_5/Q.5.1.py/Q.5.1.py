# Name: Anugya Bose
# ERP: RU-26-02330
# Unit: 5
# Question: 5.1

import pandas as pd
import numpy as np

# ---------- step 1: create the DataFrame ----------
# 15 transactions + 2 duplicate rows, with some missing values (NaN)
data = {
    "Order_ID":   ["ORD101", "ORD102", "ORD103", "ORD104", "ORD105", "ORD106", "ORD107", "ORD108",
                   "ORD109", "ORD110", "ORD111", "ORD112", "ORD113", "ORD114", "ORD115"],
    "Date":       ["2026-01-05", "2026-01-12", "2026-01-18", "2026-02-02", "2026-02-09", "2026-02-20",
                   "2026-03-03", "2026-03-15", "2026-03-22", "2026-04-04", "2026-04-17", "2026-04-29",
                   "2026-05-06", "2026-05-19", "2026-05-27"],
    "Region":     ["North", "South", "East", "West", "North", "South", "East", "West",
                   "North", np.nan, "East", "West", "North", "South", "East"],
    "Category":   ["Electronics", "Furniture", "Clothing", "Electronics", "Furniture", "Clothing",
                   "Electronics", "Furniture", "Clothing", "Electronics", "Furniture", np.nan,
                   "Electronics", "Furniture", "Clothing"],
    "Product":    ["Laptop", "Chair", "Jacket", "Mobile", "Table", "Jeans", "Tablet", "Sofa",
                   "Shirt", "Headphones", "Bed", "Dress", "Monitor", "Desk", "Shoes"],
    "Units_Sold": [5, 20, 15, np.nan, 6, 30, 8, 4, 40, 25, 3, 18, 10, 7, 22],
    "Unit_Price": [55000, 3500, 2500, 18000, 9000, 1800, 22000, np.nan, 1200, 3000, 30000,
                   2200, 12000, 8000, 2800],
}
df = pd.DataFrame(data)

# add 2 duplicate rows (copy of row 2 and row 7)
df = pd.concat([df, df.iloc[[2, 7]]], ignore_index=True)
df["Date"] = pd.to_datetime(df["Date"])

print("----- ORIGINAL DATA -----")
print(df)
print("\nShape:", df.shape)
print("\nMissing values per column:")
print(df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

# ---------- step 2: remove duplicates ----------
df = df.drop_duplicates()
df = df.reset_index(drop=True)
print("\nAfter removing duplicates, shape:", df.shape)

# ---------- step 3: fill missing values ----------
# numeric columns -> median, text columns -> mode
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

print("\nMissing values after cleaning:")
print(df.isnull().sum())

# ---------- step 4: Series arithmetic and data alignment ----------
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
print("\n----- CLEAN DATA WITH Total_Sales -----")
print(df)

# data alignment demo: pandas matches values by index label, not by position
s1 = pd.Series([100, 200, 300], index=["a", "b", "c"])
s2 = pd.Series([10, 20, 30], index=["b", "c", "d"])
print("\nData alignment demo (s1 + s2):")
print(s1 + s2)                      # labels a and d have no match -> NaN
print("With fill_value=0:")
print(s1.add(s2, fill_value=0))

# ---------- step 5: filtering with loc and iloc ----------
print("\n----- loc: sales above 100000 -----")
print(df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Region", "Product", "Total_Sales"]])

print("\n----- loc: North region orders -----")
print(df.loc[df["Region"] == "North"])

print("\n----- iloc: first 5 rows, first 4 columns -----")
print(df.iloc[:5, :4])

print("\n----- iloc: rows 3 to 6, columns 2 to 5 -----")
print(df.iloc[3:7, 2:6])

# ---------- step 6: grouped summaries ----------
print("\n----- Sales by Region -----")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n----- Sales by Category -----")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n----- Sales by Region and Category -----")
print(df.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"]))

# ---------- step 7: describe ----------
print("\n----- describe() -----")
print(df.describe())

# save cleaned data
df.to_csv("clean_sales.csv", index=False)
print("\nclean_sales.csv saved")