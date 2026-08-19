"""
Retail Sales Performance Dashboard
-----------------------------------
Run locally:   streamlit run app.py
Deploy free:   push to GitHub -> streamlit.io/cloud -> connect repo -> deploy
"""

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Retail Performance Dashboard", layout="wide")

# ---------------------------------------------------------------
# Load data
# ---------------------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("retail_sales_data.csv", parse_dates=["Order_Date", "Ship_Date"])
    return df

df = load_data()

# ---------------------------------------------------------------
# Sidebar filters
# ---------------------------------------------------------------
st.sidebar.header("Filters")

year_options = sorted(df["Order_Year"].unique())
selected_years = st.sidebar.multiselect("Year", year_options, default=year_options)

region_options = sorted(df["Region"].unique())
selected_regions = st.sidebar.multiselect("Region", region_options, default=region_options)

category_options = sorted(df["Category"].unique())
selected_categories = st.sidebar.multiselect("Category", category_options, default=category_options)

filtered = df[
    df["Order_Year"].isin(selected_years)
    & df["Region"].isin(selected_regions)
    & df["Category"].isin(selected_categories)
]

# ---------------------------------------------------------------
# Header + KPIs
# ---------------------------------------------------------------
st.title("📊 Retail Sales Performance Dashboard")
st.caption("Synthetic dataset for portfolio demonstration — pipeline, KPIs, and insights below.")

total_sales = filtered["Sales"].sum()
total_profit = filtered["Profit"].sum()
profit_margin = (total_profit / total_sales * 100) if total_sales else 0
total_orders = filtered["Order_ID"].nunique()
avg_order_value = total_sales / total_orders if total_orders else 0

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Profit", f"${total_profit:,.0f}")
col3.metric("Profit Margin", f"{profit_margin:.1f}%")
col4.metric("Total Orders", f"{total_orders:,}")
col5.metric("Avg Order Value", f"${avg_order_value:,.0f}")

st.divider()

# ---------------------------------------------------------------
# Row 1: Monthly trend + Category breakdown
# ---------------------------------------------------------------
c1, c2 = st.columns((2, 1))

with c1:
    monthly = filtered.groupby("Order_Month", as_index=False)["Sales"].sum().sort_values("Order_Month")
    fig = px.line(monthly, x="Order_Month", y="Sales", markers=True, title="Monthly Sales Trend")
    fig.update_layout(xaxis_title="Month", yaxis_title="Sales ($)")
    st.plotly_chart(fig, use_container_width=True)

with c2:
    cat = filtered.groupby("Category", as_index=False)["Sales"].sum()
    fig = px.pie(cat, names="Category", values="Sales", title="Sales by Category", hole=0.4)
    st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------------------
# Row 2: Region performance + Top sub-categories
# ---------------------------------------------------------------
c3, c4 = st.columns(2)

with c3:
    reg = filtered.groupby("Region", as_index=False)[["Sales", "Profit"]].sum().sort_values("Sales", ascending=False)
    fig = px.bar(reg, x="Region", y=["Sales", "Profit"], barmode="group", title="Sales & Profit by Region")
    st.plotly_chart(fig, use_container_width=True)

with c4:
    subcat = (
        filtered.groupby("Sub_Category", as_index=False)["Sales"]
        .sum()
        .sort_values("Sales", ascending=False)
        .head(10)
    )
    fig = px.bar(subcat, x="Sales", y="Sub_Category", orientation="h", title="Top 10 Sub-Categories by Sales")
    fig.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------------------
# Row 3: Discount impact on profit
# ---------------------------------------------------------------
st.subheader("Discount Impact on Profit")
disc = filtered.groupby("Discount", as_index=False)[["Sales", "Profit"]].sum()
fig = px.bar(disc, x="Discount", y="Profit", title="Profit by Discount Level")
fig.update_layout(xaxis_title="Discount Rate", yaxis_title="Total Profit ($)")
st.plotly_chart(fig, use_container_width=True)

# ---------------------------------------------------------------
# Insights (auto-generated from current filter selection)
# ---------------------------------------------------------------
st.divider()
st.subheader("📌 Key Insights")

best_region = reg.iloc[0]["Region"] if not reg.empty else "N/A"
worst_region = reg.iloc[-1]["Region"] if not reg.empty else "N/A"
best_month = monthly.loc[monthly["Sales"].idxmax(), "Order_Month"] if not monthly.empty else "N/A"
high_discount_profit = disc[disc["Discount"] >= 0.2]["Profit"].sum()

st.markdown(f"""
- **{best_region}** is the top-performing region by sales; **{worst_region}** lags behind — worth investigating channel mix or local demand.
- Peak sales month in the current filter selection is **{best_month}**.
- Discounts of **20%+** are associated with a combined profit of **${high_discount_profit:,.0f}** — check whether deep discounts are eroding margin faster than they drive volume.
- Average order value is **${avg_order_value:,.0f}**; compare this across segments to spot upsell opportunities.
""")

st.caption("Built with Streamlit + Plotly | Data pipeline: generate_data.py -> clean -> this dashboard")
