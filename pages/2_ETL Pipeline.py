import streamlit as st
import pandas as pd
import os

st.title("🔄 ETL Pipeline")

raw_path = "data/raw/raw_data.csv"

if not os.path.exists(raw_path):
    st.error("No raw data found. Please upload data first.")
else:

    df = pd.read_csv(raw_path)

    st.subheader("Original Data")
    st.dataframe(df)

    if st.button("Run ETL Pipeline"):

        df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

        df_clean = df.dropna()

        os.makedirs("data/curated", exist_ok=True)
        df_clean.to_csv("data/curated/clean_data.csv", index=False)

        removed = len(df) - len(df_clean)

        st.success("✅ ETL Completed!")

        col1, col2, col3 = st.columns(3)

        col1.metric("Original Rows", len(df))
        col2.metric("Clean Rows", len(df_clean))
        col3.metric("Removed Rows", removed)

        quality = (len(df_clean) / len(df)) * 100
        st.metric("Data Quality Score", f"{quality:.1f}%")
