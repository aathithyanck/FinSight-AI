import streamlit as st

def save_customer_data(data):
    st.session_state["customer_data"] = data

def get_customer_data():
    return st.session_state.get("customer_data", None)