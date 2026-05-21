import streamlit as st
import pandas as pd
import plotly.express as px

# Page Config
st.set_page_config(
    page_title="Sales Analytics Dashboard",
    layout="wide"
)

# Title
st.title("📊 Sales Analytics Dashboard")

st.write("Interactive Business Sales Dashboard")

# Load Dataset
df = pd.read_csv("data/sales.csv")

df.columns = df.columns.str.strip()

# Show Dataset
st.subheader("Dataset Preview")
st.dataframe(df.head())

# Sidebar Filters
st.sidebar.header("Filters")

region = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

category = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

# Filter Data
filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category))
]

# KPI Metrics
total_sales = filtered_df["Sales"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer ID"].nunique()

# KPI Cards
col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Sales",
    f"${total_sales:,.2f}"
)

col2.metric(
    "Total Orders",
    total_orders
)

col3.metric(
    "Total Customers",
    total_customers
)
# Sales by Category
st.subheader("Sales by Category")

category_sales = filtered_df.groupby(
    "Category"
)["Sales"].sum().reset_index()

fig_category = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    color="Category"
)

st.plotly_chart(fig_category)

# Sales by Region
st.subheader("Sales by Region")

region_sales = filtered_df.groupby(
    "Region"
)["Sales"].sum().reset_index()

fig_region = px.pie(
    region_sales,
    names="Region",
    values="Sales"
)

st.plotly_chart(fig_region)

# Top Products
st.subheader("Top Selling Products")

top_products = filtered_df.groupby(
    "Product Name"
)["Sales"].sum().reset_index()

top_products = top_products.sort_values(
    by="Sales",
    ascending=False
).head(10)

fig_products = px.bar(
    top_products,
    x="Sales",
    y="Product Name",
    orientation="h"
)

st.plotly_chart(fig_products)

# Download Filtered Data
csv = filtered_df.to_csv(index=False)

st.download_button(
    label="Download Filtered Data",
    data=csv,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)
