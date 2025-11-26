import streamlit as st
import pandas as pd
import plotly.express as px
import datetime
import os


html_title = """
    <style>
        .title-test {
            font-weight: bold;
            padding: 5px;
            border-radius: 6px;
            color: yellow;
            background-color: black;
        }
    </style>
    <center><h1 class="title-test">Adidas Interactive Sales Dashboard</h1></center>
"""
st.markdown(html_title, unsafe_allow_html=True)

file_name = "Adidas_Sales.xlsx"

if not os.path.exists(file_name):
    retailers = ["Amazon", "Flipkart", "Adidas Store", "Myntra", "Walmart", "Decathlon"]
    regions = ["North", "South", "West", "East", "North", "West"]
    cities = ["Delhi", "Bangalore", "Mumbai", "Kolkata", "Chandigarh", "Pune"]

    n = 72  
    data = {
        "Retailer": retailers * (n // len(retailers)),
        "Region": regions * (n // len(regions)),
        "City": cities * (n // len(cities)),
        "Date": pd.date_range(start="2023-01-01", periods=n, freq="ME"),
        "Sales": [abs(int(80000 + (20000 * i) % 50000)) for i in range(n)]
    }

    df = pd.DataFrame(data)
    df.to_excel(file_name, index=False)
else:
    df = pd.read_excel(file_name)

st.sidebar.header("🔎 Filter Data")

retailers = st.sidebar.multiselect("Select Retailer(s)", options=df["Retailer"].unique(), default=df["Retailer"].unique())
regions = st.sidebar.multiselect("Select Region(s)", options=df["Region"].unique(), default=df["Region"].unique())
date_range = st.sidebar.date_input("Select Date Range", 
                                   [df["Date"].min(), df["Date"].max()])

df_filtered = df[
    (df["Retailer"].isin(retailers)) &
    (df["Region"].isin(regions)) &
    (df["Date"].between(pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])))
]

col1, col2 = st.columns(2)

with col1:
    fig1 = px.bar(
        df_filtered,
        x="Retailer",
        y="Sales",
        color="Region",
        title="Total Sales by Retailer",
        template="plotly_dark"
    )
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    fig2 = px.line(
        df_filtered,
        x="Date",
        y="Sales",
        color="Retailer",
        title="Monthly Sales Trend",
        template="plotly_dark"
    )
    st.plotly_chart(fig2, use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    fig3 = px.treemap(
        df_filtered,
        path=["Region", "City"],
        values="Sales",
        title="Sales by Region and City",
        template="plotly_dark"
    )
    st.plotly_chart(fig3, use_container_width=True)


with col4:
    fig4 = px.area(
        df_filtered,
        x="Date",
        y="Sales",
        color="Region",
        title="Sales Over Time by Region",
        template="plotly_dark"
    )
    st.plotly_chart(fig4, use_container_width=True)

st.sidebar.write(f"📅 Last updated: {datetime.datetime.now().strftime('%d %b %Y %H:%M:%S')}")
