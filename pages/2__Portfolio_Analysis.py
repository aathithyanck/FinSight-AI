import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Customer Portfolio Analysis")

uploaded_file = st.file_uploader(
    "Upload Customer CSV",
    type=["csv"]
)

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    st.success("File Uploaded Successfully")

    st.subheader("Customer Data")

    st.dataframe(df)

    st.markdown("---")

    st.subheader("Portfolio Summary")

    st.metric("Total Customers", len(df))

    numeric_cols = df.select_dtypes(include="number").columns

    if "Income" in df.columns:
        st.metric(
            "Average Income",
            f"₹{df['Income'].mean():,.0f}"
        )

    if "Savings" in df.columns:
        st.metric(
            "Average Savings",
            f"₹{df['Savings'].mean():,.0f}"
        )

    if "Income" in df.columns:

        fig = px.histogram(
            df,
            x="Income",
            title="Income Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )