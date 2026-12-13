# 8. Data Apps - Sales Dashboard with Caching

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Sales Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("sales.csv")
    df["date"] = pd.to_datetime(df["date"])
    df["revenue"] = df["units"] * df["price"]
    return df

df = load_data()

# Part B - filters

st.sidebar.title("Filters")
all_regions = sorted(df["region"].unique())
regions = st.sidebar.multiselect("Region", all_regions, default=all_regions)
product = st.sidebar.selectbox("Product", ["All", "Laptop", "Mouse", "Keyboard"])

filtered = df[df["region"].isin(regions)]
if product != "All":
    filtered = filtered[filtered["product"] == product]

st.title("Sales Dashboard")

if filtered.empty:
    st.warning("No data for the selected filters")
    st.stop()

# Part C - Summary and charts

c1, c2, c3 = st.columns(3)

c1.metric("Total revenue", f"₹{filtered['revenue'].sum():,}")
c2.metric("Total units", int(filtered["units"].sum()))
c3.metric("Orders", len(filtered))

st.dataframe(filtered)

st.subheader("Revenue by product")
st.bar_chart(filtered.groupby("product")["revenue"].sum())

st.subheader("Revenue by month")
monthly = filtered.groupby(filtered["date"].dt.strftime("%Y-%m"))["revenue"].sum()
st.line_chart(monthly)