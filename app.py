import streamlit as st
import plotly.express as px
from recomm_eng import get_recommendations
from finance_calc import calculate_financial_score








# ----------------------------------------------------
# Page Configuration
# ----------------------------------------------------
st.set_page_config(
    page_title="FinSight AI",
    page_icon="💰",
    layout="wide"
)

# ----------------------------------------------------
# Title
# ----------------------------------------------------
st.title("💰 FinSight AI")
st.subheader("Your Personal Financial Health Coach")

st.markdown("---")

# ----------------------------------------------------
# User Information
# ----------------------------------------------------

st.header("👤 Personal Information")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Full Name")
    age = st.number_input("Age", min_value=18, max_value=100, value=25)
    occupation = st.text_input("Occupation")

with col2:
    monthly_income = st.number_input(
        "Monthly Income (₹)",
        min_value=0,
        value=50000,
        step=1000
    )

    savings = st.number_input(
        "Current Savings (₹)",
        min_value=0,
        value=100000,
        step=1000
    )

st.markdown("---")

# ----------------------------------------------------
# Monthly Expenses
# ----------------------------------------------------

st.header("💸 Monthly Expenses")

col3, col4 = st.columns(2)

with col3:
    rent = st.number_input("🏠 Rent", min_value=0, value=15000)
    food = st.number_input("🍛 Food", min_value=0, value=7000)
    transport = st.number_input("🚗 Transportation", min_value=0, value=3000)

with col4:
    shopping = st.number_input("🛍 Shopping", min_value=0, value=5000)
    entertainment = st.number_input("🎬 Entertainment", min_value=0, value=4000)
    emi = st.number_input("💳 EMI / Loan", min_value=0, value=10000)

st.markdown("---")

investment = st.number_input(
    "📈 Monthly Investment",
    min_value=0,
    value=5000
)

st.markdown("---")

if st.button("🔍 Analyze My Financial Health"):

    result = calculate_financial_score(
        monthly_income,
        rent,
        food,
        transport,
        shopping,
        entertainment,
        emi,
        investment,
    )

    st.success("Analysis Completed Successfully!")

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Financial Score",
        f"{result['financial_score']}/100"
    )

    col2.metric(
        "Monthly Savings",
        f"₹{result['monthly_savings']:,}"
    )

    col3.metric(
        "Savings Rate",
        f"{result['savings_rate']:.1f}%"
    )
    st.info(f"Financial Health Status: {result['status']}")
    st.warning(f"Risk Level: {result['risk']}")

    st.markdown("---")

    st.write("### Financial Summary")

    st.write(f"Total Monthly Expense : ₹{result['total_expense']:,}")
    st.write(f"Monthly Savings : ₹{result['monthly_savings']:,}")
    expense_data = {
    "Category": [
        "Rent",
        "Food",
        "Transport",
        "Shopping",
        "Entertainment",
        "EMI",
        "Investment",
    ],
    "Amount": [
        rent,
        food,
        transport,
        shopping,
        entertainment,
        emi,
        investment,
    ],
    }
    fig = px.pie(
        expense_data,
        names="Category",
        values="Amount",
        title="Monthly Expense Distribution",
    )

    st.plotly_chart(fig, width='stretch')
    st.markdown("## 🤖 AI Financial Insights")

    recommendations = get_recommendations(
        result["financial_score"],
        result["savings_rate"],
        result["emi_ratio"],
    )

    for recommendation in recommendations:
        st.write(recommendation)