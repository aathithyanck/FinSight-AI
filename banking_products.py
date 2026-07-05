def recommend_products(score, savings_rate):
    products = []

    if score >= 85:
        products.append("🏦 Premium Savings Account")

    if savings_rate < 20:
        products.append("💰 Recurring Deposit")

    if score >= 70:
        products.append("📈 Mutual Fund SIP")

    if score >= 80:
        products.append("💳 Platinum Credit Card")

    if not products:
        products.append("🏦 Basic Savings Account")

    return products