import streamlit as st
from styles import load_css

st.set_page_config(
    page_title="FinSight AI",
    page_icon="💰",
    layout="wide"
)

st.markdown(load_css(), unsafe_allow_html=True)

st.markdown(
    "<div class='main-title'>🏦 FinSight AI</div>",
    unsafe_allow_html=True,
)

st.markdown(
    "<div class='sub-title'>Smart Customer Risk & Relationship Manager</div>",
    unsafe_allow_html=True,
)

st.markdown("---")

st.markdown("""
# 🏠 Dashboard

Welcome to **FinSight AI**.

This application helps banking professionals:

- 👤 Analyze Customer Financial Health
- 📊 Perform Financial Analysis
- 🤖 Generate AI Insights
- 🏦 Recommend Banking Products
- 📄 Generate PDF Reports

👉 Use the sidebar to navigate.
""")