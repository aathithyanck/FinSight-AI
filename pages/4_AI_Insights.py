import streamlit as st
from utils import get_customer_data
from recomm_eng import get_recommendations
from banking_products import recommend_products

st.set_page_config(page_title="AI Insights", page_icon="🤖")

st.title("🤖 AI Financial Insights")

data = get_customer_data()

if data is None:
    st.warning("Please complete Customer Analysis first.")
    st.stop()

st.subheader("📋 Financial Assessment")

score = data["score"]
savings_rate = data["savings_rate"]
emi_ratio = (data["emi"] / data["income"]) * 100

# Overall Status
if score >= 85:
    st.success("🟢 Excellent Financial Health")
elif score >= 70:
    st.info("🟡 Good Financial Health")
elif score >= 50:
    st.warning("🟠 Needs Improvement")
else:
    st.error("🔴 Critical Financial Health")

st.markdown("---")

st.subheader("📊 AI Recommendations")

recommendations = get_recommendations(
    score,
    savings_rate,
    emi_ratio
)

for rec in recommendations:
    st.success(rec)

st.markdown("---")

st.subheader("🏦 Recommended Banking Products")

products = recommend_products(
    score,
    savings_rate
)

for product in products:
    st.success(product)

st.markdown("---")

st.subheader("📈 Financial Ratios")

col1, col2, col3 = st.columns(3)

col1.metric("Financial Score", f"{score}/100")
col2.metric("Savings Rate", f"{savings_rate:.1f}%")
col3.metric("EMI Ratio", f"{emi_ratio:.1f}%")