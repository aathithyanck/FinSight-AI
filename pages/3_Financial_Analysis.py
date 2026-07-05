import streamlit as st
import plotly.graph_objects as go
import plotly.express as px

from utils import get_customer_data

st.set_page_config(
    page_title="Financial Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Financial Analysis")

# Get customer data from session
data = get_customer_data()

if data is None:
    st.warning("⚠ Please complete the Customer Analysis first.")
    st.stop()

# ==========================================================
# KPI Cards
# ==========================================================

col1, col2, col3 = st.columns(3)

col1.metric("💰 Monthly Income", f"₹{data['income']:,}")
col2.metric("💸 Total Expenses", f"₹{data['expenses']:,}")
col3.metric("💵 Monthly Savings", f"₹{data['savings']:,}")

st.markdown("---")

# ==========================================================
# Income vs Expense Chart
# ==========================================================

st.subheader("📈 Income vs Expense Analysis")

bar_chart = go.Figure()

bar_chart.add_bar(
    x=["Income", "Expenses", "Savings"],
    y=[
        data["income"],
        data["expenses"],
        data["savings"],
    ],
)

bar_chart.update_layout(
    title="Income vs Expense",
    xaxis_title="Category",
    yaxis_title="Amount (₹)",
)

st.plotly_chart(bar_chart, use_container_width=True)

# ==========================================================
# Expense Distribution Pie Chart
# ==========================================================

st.subheader("🥧 Monthly Expense Distribution")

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
        data["rent"],
        data["food"],
        data["transport"],
        data["shopping"],
        data["entertainment"],
        data["emi"],
        data["investment"],
    ],
}

pie_chart = px.pie(
    expense_data,
    names="Category",
    values="Amount",
    title="Expense Breakdown",
)

st.plotly_chart(pie_chart, use_container_width=True)

st.markdown("---")

# ==========================================================
# Financial Ratios
# ==========================================================

st.subheader("📊 Financial Ratios")

savings_rate = data["savings_rate"]

investment_ratio = (
    data["investment"] / data["income"] * 100
    if data["income"] > 0
    else 0
)

emi_ratio = (
    data["emi"] / data["income"] * 100
    if data["income"] > 0
    else 0
)

st.write("### Savings Rate")
st.progress(min(savings_rate / 100, 1.0))
st.write(f"**Savings Rate:** {savings_rate:.1f}%")

st.write(f"**Investment Ratio:** {investment_ratio:.1f}%")
st.write(f"**EMI Ratio:** {emi_ratio:.1f}%")

st.markdown("---")

# ==========================================================
# Financial Summary
# ==========================================================

st.subheader("📋 Financial Summary")

summary = {
    "Metric": [
        "Monthly Income",
        "Total Expenses",
        "Monthly Savings",
        "Savings Rate",
        "Investment Ratio",
        "EMI Ratio",
    ],
    "Value": [
        f"₹{data['income']:,}",
        f"₹{data['expenses']:,}",
        f"₹{data['savings']:,}",
        f"{savings_rate:.1f}%",
        f"{investment_ratio:.1f}%",
        f"{emi_ratio:.1f}%",
    ],
}

st.table(summary)