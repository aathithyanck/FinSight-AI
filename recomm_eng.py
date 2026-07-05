def get_recommendations(score, savings_rate, emi_ratio):
    recommendations = []

    if score >= 85:
        recommendations.append(
            "✅ Excellent financial profile. Eligible for premium banking products."
        )
    elif score >= 70:
        recommendations.append(
            "✅ Good financial health. Continue maintaining your savings."
        )
    else:
        recommendations.append(
            "⚠ Improve your monthly savings to strengthen your financial profile."
        )

    if savings_rate < 20:
        recommendations.append(
            "💰 Try to save at least 20% of your monthly income."
        )

    if emi_ratio > 30:
        recommendations.append(
            "💳 EMI burden is high. Consider reducing existing debt."
        )

    return recommendations