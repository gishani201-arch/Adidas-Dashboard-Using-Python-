import streamlit as st
import pandas as pd
import datetime
import plotly.express as px
import os

html_title = """
    <style>
        .title-test {
            font-weight: bold;
            padding: 5px;
            border-radius: 6px;
            color: white;
            background-color: #1f77b4;
        }
    </style>
    <center><h1 class="title-test">Adidas Interactive Dashboard</h1></center>
"""

st.markdown(html_title, unsafe_allow_html=True)

col3, col4, col5 = st.columns([0.1, 0.45, 0.45])

with col3:
    box_date = str(datetime.datetime.now().strftime("%d %b %Y"))
    st.write(f"Last updated on: \n {box_date}")


file_name = "Adidas.xlsx"

if not os.path.exists(file_name):
    data = {
        "Retailer": [
            "Amazon", "Flipkart", "Adidas Store", "Myntra", "Walmart",
            "Decathlon", "Reliance Trends", "Ajio", "Best Buy", "Target"
        ],
        "Totalsales": [
            125000, 98000, 150000, 87000, 112000,
            132000, 94000, 88000, 102000, 118000
        ]
    }
    df = pd.DataFrame(data)
    df.to_excel(file_name, index=False)
else:
    df = pd.read_excel(file_name)

with col4:
    fig = px.bar(
        df,
        x="Retailer",
        y="Totalsales",
        labels={"Totalsales": "Total Sales ($)"},
        title="Total Sales by Retailer",
        hover_data=["Totalsales"],
        template="gridon",
        height=500
    )
    st.plotly_chart(fig, use_container_width=True)
