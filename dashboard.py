import streamlit as st
import sqlite3
import pandas as pd

# Connect to the SQLite warehouse
conn = sqlite3.connect("warehouse.db", check_same_thread=False)
df = pd.read_sql("SELECT * FROM customers", conn)

# Page configuration
st.set_page_config(page_title="Customer Dashboard", layout="wide")
st.title("🧠 Customer Personality Dashboard")

# Sidebar filters
st.sidebar.header("🔎 Filters")

education = st.sidebar.multiselect(
    "Education Level", options=df["education"].unique(), default=df["education"].unique()
)

marital = st.sidebar.multiselect(
    "Marital Status", options=df["marital_status"].unique(), default=df["marital_status"].unique()
)

# Apply filters
filtered_df = df[
    (df["education"].isin(education)) &
    (df["marital_status"].isin(marital))
]

st.markdown("## 📊 Summary Stats")
col1, col2, col3 = st.columns(3)
col1.metric("Total Customers", len(filtered_df))
col2.metric("Avg Income", f"${filtered_df['income'].mean():,.0f}")
col3.metric("Avg Total Spent", f"${filtered_df['total_spent'].mean():,.2f}")

st.markdown("## 💸 Spend Analysis")

st.bar_chart(filtered_df.groupby("education")["total_spent"].mean())
st.line_chart(filtered_df.set_index("dt_customer")[["total_spent"]].sort_index())

st.markdown("## 📄 Data Preview")
st.dataframe(filtered_df)

conn.close()
