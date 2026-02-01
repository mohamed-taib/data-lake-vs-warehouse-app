import streamlit as st
import pandas as pd

st.title("⚖️ Data Lake vs Data Warehouse")

comparison = pd.DataFrame({
    "Feature": ["Schema", "Data Quality", "Flexibility", "Best For"],
    "Data Lake": [
        "Schema-on-Read",
        "Raw",
        "Very High",
        "Data Scientists"
    ],
    "Data Warehouse": [
        "Schema-on-Write",
        "Clean",
        "Moderate",
        "Business Analysts"
    ]
})

st.table(comparison)
