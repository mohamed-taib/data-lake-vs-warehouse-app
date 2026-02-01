import streamlit as st
import pandas as pd
import os

st.title("🏢 Data Warehouse — Curated Data")

clean_path = "data/curated/clean_data.csv"

if not os.path.exists(clean_path):
    st.error("No curated data found. Run the ETL pipeline first.")
else:

    df = pd.read_csv(clean_path)

    st.success("✅ Schema-on-Write enforced. Data is analytics-ready.")

    st.dataframe(df)
