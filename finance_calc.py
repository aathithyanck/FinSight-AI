def calculate_financial_score(
    income,
    rent,
    food,
    transport,
    shopping,
    entertainment,
    emi,
    investment,
):
    total_expense = (
        rent
        + food
        + transport
        + shopping
        + entertainment
        + emi
        + investment
    )

    savings = income - total_expense

    if income == 0:
        savings_rate = 0
    else:
        savings_rate = (savings / income) * 100

    score = 50

    # Savings Rate
    if savings_rate >= 30:
        score += 25
    elif savings_rate >= 20:
        score += 20
    elif savings_rate >= 10:
        score += 10

    # EMI Check
    if emi <= income * 0.30:
        score += 15

    # Investment Check
    if investment >= income * 0.10:
        score += 10

    score = min(score, 100)

    if score >= 85:
        status = "Excellent 🟢"
        risk = "Low Risk"
    elif score >= 70:
        status = "Good 🟡"
        risk = "Moderate Risk"
    elif score >= 50:
        status = "Needs Improvement 🟠"
        risk = "High Risk"
    else:
        status = "Critical 🔴"
        risk = "Critical Risk"

    emi_ratio = 0
    if income > 0:
        emi_ratio = (emi / income) * 100

    return {
        "total_expense": total_expense,
        "monthly_savings": savings,
        "savings_rate": savings_rate,
        "financial_score": score,
        "status": status,
        "risk": risk,
        "emi_ratio": emi_ratio,
    }