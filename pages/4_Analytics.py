import streamlit as st
import pandas as pd
import os
import plotly.express as px

st.title("📊 Analytics Dashboard")

clean_path = "data/curated/clean_data.csv"

if not os.path.exists(clean_path):
    st.error("Run ETL first.")
else:

    df = pd.read_csv(clean_path)

    revenue = df.groupby("product")["amount"].sum().reset_index()

    fig = px.bar(
        revenue,
        x="product",
        y="amount",
        title="Revenue by Product"
    )

    st.plotly_chart(fig, use_container_width=True)
