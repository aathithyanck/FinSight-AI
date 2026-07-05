import streamlit as st
from utils import get_customer_data
from report_gen import generate_report

st.title("📄 Financial Report")

data = get_customer_data()

if data is None:
    st.warning("Please complete Customer Analysis first.")
    st.stop()

if st.button("Generate PDF Report"):

    filename = generate_report(data)

    with open(filename, "rb") as file:

        st.download_button(
            label="📥 Download Report",
            data=file,
            file_name=filename,
            mime="application/pdf",
        )

    st.success("Report Generated Successfully!")