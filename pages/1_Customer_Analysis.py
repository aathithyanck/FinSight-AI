import streamlit as st
import plotly.express as px
from recomm_eng import get_recommendations
from finance_calc import calculate_financial_score
from banking_products import recommend_products
from utils import save_customer_data
import plotly.graph_objects as go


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

customer_data = {
    "name": name,
    "age": age,
    "occupation": occupation,

    "income": monthly_income,
    "expenses": result["total_expense"],
    "savings": result["monthly_savings"],
    "savings_rate": result["savings_rate"],

    "score": result["financial_score"],
    "status": result["status"],
    "risk": result["risk"],
    "loan_status": result["loan_status"],

    "rent": rent,
    "food": food,
    "transport": transport,
    "shopping": shopping,
    "entertainment": entertainment,
    "emi": emi,
    "investment": investment,
}
save_customer_data(customer_data)



st.success("Analysis Completed Successfully!")
st.subheader("Overall Financial Health")
st.progress(result["financial_score"] / 100)

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Financial Score",
    f"{result['financial_score']}/100"
)

col2.metric(
    "Savings",
    f"₹{result['monthly_savings']:,}"
)

col3.metric(
    "Savings Rate",
    f"{result['savings_rate']:.1f}%"
)

col4.metric(
    "Loan Eligibility",
    result["loan_status"]
)
if result["financial_score"] >= 85:
    st.success(result["status"])

elif result["financial_score"] >= 70:
    st.warning(result["status"])

else:
    st.error(result["status"])

    



st.warning(f"Risk Level: {result['risk']}")

st.markdown("---")

st.write("### Financial Summary")
summary = {
    "Item": [
        "Monthly Income",
        "Total Expenses",
        "Monthly Savings",
        "Savings Rate",
    ],
    "Value": [
        f"₹{monthly_income:,}",
        f"₹{result['total_expense']:,}",
        f"₹{result['monthly_savings']:,}",
        f"{result['savings_rate']:.1f}%",
    ],
}
st.table(summary)

st.write(f"Total Monthly Expense : ₹{result['total_expense']:,}")
st.write(f"Monthly Savings : ₹{result['monthly_savings']:,}")
    
    
    



bar = go.Figure()

bar.add_bar(
    x=["Income", "Expense", "Savings"],
    y=[
        monthly_income,
        result["total_expense"],
        result["monthly_savings"],
    ]
)

bar.update_layout(
    title="Income vs Expense Analysis"
)

st.plotly_chart(bar, use_container_width=True)