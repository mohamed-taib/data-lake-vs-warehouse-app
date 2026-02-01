import streamlit as st

st.set_page_config(
    page_title="Data Lake vs Warehouse",
    layout="wide"
)

st.title("🚀 Data Lake vs Data Warehouse — Interactive Simulator")

st.markdown("""
## 📚 Research Context

Modern organizations generate massive volumes of structured, semi-structured, 
and unstructured data. Managing this data efficiently is a major challenge 
for data engineers and decision-makers.

Two dominant architectures have emerged:

- 🌊 **Data Lakes** — designed to store raw data in its native format.
- 🏢 **Data Warehouses** — optimized for clean, structured, and analytics-ready data.

Understanding the operational differences between these architectures is critical 
for building scalable and reliable data platforms.
""")

st.markdown("---")

st.markdown("""
## 🎯 Project Objective

This project aims to **design and implement an interactive platform** that demonstrates 
how data moves through modern data architectures.

The application allows users to:

✅ Ingest raw datasets into a simulated Data Lake  
✅ Observe schema-on-read behavior  
✅ Execute an ETL pipeline to clean and transform data  
✅ Store curated datasets in a Data Warehouse  
✅ Perform analytics on trusted data  
✅ Compare both architectures side-by-side  

👉 The goal is to bridge the gap between **theoretical concepts** and **real-world data engineering practices**.
""")

st.markdown("---")

st.markdown("""
## 🧠 Key Architectural Concepts Demonstrated

- **Schema-on-Read:** Data is stored without validation and interpreted during analysis.
- **Schema-on-Write:** Data is cleaned and structured before storage.
- **ETL Pipelines:** Ensure data quality and consistency.
- **Analytics Readiness:** Reliable data leads to accurate business insights.
""")

st.markdown("---")

st.info("""
💡 **Educational Purpose:**  
This simulator provides a hands-on environment for understanding how raw data 
is transformed into trusted analytics, preparing students and practitioners 
for modern data engineering workflows.
""")
