import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Retail Sales Dashboard",
    layout="wide"
)

st.title("📊 Retail Sales Dashboard")

# -----------------------------
# Load Data
# -----------------------------
df = pd.read_csv("../sales_data.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# -----------------------------
# Sidebar Filters
# -----------------------------
st.sidebar.header("Filters")

region_filter = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

category_filter = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

# Auto-handle empty selection
if not region_filter:
    region_filter = df["Region"].unique()

if not category_filter:
    category_filter = df["Category"].unique()

# -----------------------------
# Apply Filters
# -----------------------------
filtered_df = df[
    (df["Region"].isin(region_filter)) &
    (df["Category"].isin(category_filter))
].copy()

# -----------------------------
# KPIs
# -----------------------------
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()

col1, col2 = st.columns(2)
col1.metric("Total Sales", f"₹{total_sales}")
col2.metric("Total Profit", f"₹{total_profit}")

st.markdown("---")

# -----------------------------
# Sales by Category
# -----------------------------
st.subheader("Sales by Category")

sales_by_category = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
)

fig1, ax1 = plt.subplots()
sales_by_category.plot(kind="bar", ax=ax1)
ax1.set_xlabel("Category")
ax1.set_ylabel("Sales")

st.pyplot(fig1)

# -----------------------------
# Profit by Region
# -----------------------------
st.subheader("Profit by Region")

profit_by_region = (
    filtered_df.groupby("Region")["Profit"]
    .sum()
)

fig2, ax2 = plt.subplots()
profit_by_region.plot(kind="bar", ax=ax2)
ax2.set_xlabel("Region")
ax2.set_ylabel("Profit")

st.pyplot(fig2)

# -----------------------------
# Monthly Sales Trend
# -----------------------------
st.subheader("Monthly Sales Trend")

filtered_df["Month"] = filtered_df["Order_Date"].dt.to_period("M").astype(str)

monthly_sales = (
    filtered_df.groupby("Month")["Sales"]
    .sum()
)

fig3, ax3 = plt.subplots()
monthly_sales.plot(kind="line", marker="o", ax=ax3)
ax3.set_xlabel("Month")
ax3.set_ylabel("Sales")

st.pyplot(fig3)
