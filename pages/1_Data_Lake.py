import streamlit as st
import pandas as pd
import os

st.title("🌊 Data Lake — Raw Storage")

uploaded = st.file_uploader("Upload a raw dataset", type=["csv"])

if uploaded:

    df = pd.read_csv(uploaded)

    # Save raw file
    os.makedirs("data/raw", exist_ok=True)
    df.to_csv("data/raw/raw_data.csv", index=False)

    st.warning("⚠️ Schema-on-Read: No validation applied!")

    st.subheader("Raw Dataset")
    st.dataframe(df)

    st.success("✅ Data successfully stored in the Data Lake.")
