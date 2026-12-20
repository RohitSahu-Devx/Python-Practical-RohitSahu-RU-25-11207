# Name: Rohit Sahu | Roll No: RU-25-11207 | Unit: 5 | Question: 5.1
"""Pandas sales data cleaning, alignment, filtering and aggregation."""

import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "sales_cleaned.csv"


def main():
    data = [
        [1001, "2026-11-01", "North", "Electronics", "Mouse", 3, 500],
        [1002, "2026-11-02", "South", "Books", "Python Guide", 2, 450],
        [1003, "2026-11-03", "East", "Clothing", "T-Shirt", 5, 300],
        [1004, "2026-11-04", "West", "Electronics", "Keyboard", 2, 1200],
        [1005, "2026-11-05", "North", "Books", "AI Basics", 4, 600],
        [1006, "2026-11-06", "South", "Clothing", "Jacket", 1, 1800],
        [1007, "2026-11-07", "East", "Electronics", "Headphones", 2, 1500],
        [1008, "2026-11-08", "West", "Books", "Data Science", 3, 700],
        [1009, "2026-11-09", "North", "Clothing", "Jeans", 2, 900],
        [1010, "2026-11-10", "South", "Electronics", "Webcam", 1, 2200],
        [1011, "2026-11-11", "East", "Books", "Python Guide", 2, 450],
        [1012, "2026-11-12", "West", "Clothing", "Shoes", 2, 1400],
        [1013, "2026-11-13", "North", "Electronics", "Mouse", None, 500],
        [1014, "2026-11-14", "South", "Books", "AI Basics", 3, None],
        [1015, "2026-11-15", "East", "Clothing", "T-Shirt", 4, 300],
        [1015, "2026-11-15", "East", "Clothing", "T-Shirt", 4, 300],
        [1004, "2026-11-04", "West", "Electronics", "Keyboard", 2, 1200],
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    df = pd.DataFrame(data, columns=columns)
    print("--- ORIGINAL DATA ---")
    print(df.to_string(index=False))

    df = df.drop_duplicates().copy()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Date"] = pd.to_datetime(df["Date"])

    # Series arithmetic aligns values by index.
    units = df["Units_Sold"]
    prices = df["Unit_Price"]
    df["Total_Sales"] = units.mul(prices)

    print("\n--- CLEANED DATA ---")
    print(df.to_string(index=False))
    print("\nloc example (North region):")
    print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
    print("\niloc example (first five rows):")
    print(df.iloc[:5, :])

    print("\n--- REGION SUMMARY ---")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\n--- CATEGORY SUMMARY ---")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\n--- DESCRIPTIVE STATISTICS ---")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

    df.to_csv(OUTPUT, index=False)
    print(f"\nCleaned data saved to {OUTPUT.name}")


if __name__ == "__main__":
    main()
