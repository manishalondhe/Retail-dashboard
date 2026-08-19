"""
Generates a realistic synthetic retail sales dataset for the
Sales/Retail Performance Dashboard portfolio project.

Run: python generate_data.py
Output: retail_sales_data.csv
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(42)

# ---- Config ----
N_ROWS = 6000
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2025, 12, 31)

regions = ["North", "South", "East", "West", "Central"]
categories = {
    "Furniture": ["Chairs", "Tables", "Bookcases", "Storage"],
    "Technology": ["Phones", "Laptops", "Accessories", "Copiers"],
    "Office Supplies": ["Binders", "Paper", "Art", "Labels", "Envelopes"],
}
segments = ["Consumer", "Corporate", "Home Office"]
ship_modes = ["Standard Class", "Second Class", "First Class", "Same Day"]

# ---- Generate ----
rows = []
date_range_days = (END_DATE - START_DATE).days

for i in range(N_ROWS):
    order_date = START_DATE + timedelta(days=int(np.random.randint(0, date_range_days)))
    ship_days = np.random.choice([1, 2, 3, 4, 5, 7], p=[0.15, 0.25, 0.25, 0.15, 0.1, 0.1])
    ship_date = order_date + timedelta(days=int(ship_days))

    category = np.random.choice(list(categories.keys()), p=[0.25, 0.35, 0.40])
    sub_category = np.random.choice(categories[category])
    region = np.random.choice(regions, p=[0.22, 0.20, 0.28, 0.20, 0.10])
    segment = np.random.choice(segments, p=[0.5, 0.3, 0.2])
    ship_mode = np.random.choice(ship_modes, p=[0.55, 0.2, 0.15, 0.1])

    # Base price varies by category, with seasonal + regional noise
    base_price = {"Furniture": 250, "Technology": 400, "Office Supplies": 35}[category]
    seasonality = 1 + 0.25 * np.sin(2 * np.pi * order_date.month / 12)
    unit_price = round(base_price * seasonality * np.random.uniform(0.6, 1.8), 2)

    quantity = np.random.randint(1, 8)
    discount = np.random.choice([0, 0.05, 0.1, 0.15, 0.2, 0.3], p=[0.4, 0.15, 0.15, 0.1, 0.1, 0.1])

    sales = round(unit_price * quantity * (1 - discount), 2)
    margin_rate = {"Furniture": 0.12, "Technology": 0.18, "Office Supplies": 0.30}[category]
    profit = round(sales * margin_rate * np.random.uniform(0.5, 1.3) - (sales * discount * 0.3), 2)

    rows.append({
        "Order_ID": f"ORD-{100000 + i}",
        "Order_Date": order_date.strftime("%Y-%m-%d"),
        "Ship_Date": ship_date.strftime("%Y-%m-%d"),
        "Ship_Mode": ship_mode,
        "Customer_ID": f"CUST-{np.random.randint(1000, 1500)}",
        "Segment": segment,
        "Region": region,
        "Category": category,
        "Sub_Category": sub_category,
        "Quantity": quantity,
        "Unit_Price": unit_price,
        "Discount": discount,
        "Sales": sales,
        "Profit": profit,
    })

df = pd.DataFrame(rows)

# Inject a bit of realistic messiness (nulls, dupes) then clean it in a documented way
dupe_sample = df.sample(15, random_state=1)
df = pd.concat([df, dupe_sample], ignore_index=True)
null_idx = df.sample(20, random_state=2).index
df.loc[null_idx, "Ship_Mode"] = np.nan

df.to_csv("retail_sales_data_raw.csv", index=False)

# ---- Cleaned version (what you'd actually load into Power BI) ----
clean = df.drop_duplicates(subset="Order_ID").copy()
clean["Ship_Mode"] = clean["Ship_Mode"].fillna("Standard Class")
clean["Order_Date"] = pd.to_datetime(clean["Order_Date"])
clean["Ship_Date"] = pd.to_datetime(clean["Ship_Date"])
clean["Order_Month"] = clean["Order_Date"].dt.to_period("M").astype(str)
clean["Order_Year"] = clean["Order_Date"].dt.year
clean["Delivery_Days"] = (clean["Ship_Date"] - clean["Order_Date"]).dt.days

clean.to_csv("retail_sales_data.csv", index=False)

print(f"Raw rows: {len(df)}  |  Cleaned rows: {len(clean)}")
print("Saved: retail_sales_data_raw.csv (messy) and retail_sales_data.csv (clean, import this one)")
