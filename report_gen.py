from fpdf import FPDF
from datetime import datetime


def generate_report(customer, filename="Financial_Report.pdf"):

    pdf = FPDF()
    pdf.add_page()

    pdf.set_auto_page_break(auto=True, margin=15)

    # ----------------------------
    # Title
    # ----------------------------

    pdf.set_font("Helvetica", "B", 20)
    pdf.cell(0, 12, "FinSight AI", ln=True, align="C")

    pdf.set_font("Helvetica", "", 14)
    pdf.cell(0, 10, "Customer Financial Analysis Report", ln=True, align="C")

    pdf.ln(8)

    # ----------------------------
    # Customer Details
    # ----------------------------

    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, "Customer Information", ln=True)

    pdf.set_font("Helvetica", "", 12)

    pdf.cell(0, 8, f"Name : {customer['name']}", ln=True)
    pdf.cell(0, 8, f"Age : {customer['age']}", ln=True)
    pdf.cell(0, 8, f"Occupation : {customer['occupation']}", ln=True)

    pdf.ln(5)

    # ----------------------------
    # Financial Details
    # ----------------------------

    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, "Financial Details", ln=True)

    pdf.set_font("Helvetica", "", 12)

    pdf.cell(0, 8, f"Monthly Income : Rs. {customer['income']}", ln=True)
    pdf.cell(0, 8, f"Monthly Expenses : Rs. {customer['expenses']}", ln=True)
    pdf.cell(0, 8, f"Monthly Savings : Rs. {customer['savings']}", ln=True)

    pdf.cell(0, 8, f"Savings Rate : {customer['savings_rate']:.1f}%", ln=True)

    pdf.cell(0, 8, f"Financial Score : {customer['score']}/100", ln=True)

    status = (
        customer["status"]
        .replace("🟢", "")
        .replace("🟡", "")
        .replace("🟠", "")
        .replace("🔴", "")
        .strip()
    )

    pdf.cell(0, 8, f"Financial Status : {status}", ln=True)


    risk = (
    customer["risk"]
    .replace("🟢", "")
    .replace("🟡", "")
    .replace("🟠", "")
    .replace("🔴", "")
    .strip()
    )

    loan = (
        customer["loan_status"]
        .replace("✅", "")
        .replace("❌", "")
        .replace("🟡", "")
        .strip()
    )
    pdf.cell(0, 8, f"Risk Level : {risk}", ln=True)
    pdf.cell(0, 8, f"Loan Eligibility : {loan}", ln=True)
    pdf.ln(5)

    # ----------------------------
    # Expense Breakdown
    # ----------------------------

    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, "Expense Breakdown", ln=True)

    pdf.set_font("Helvetica", "", 12)

    pdf.cell(0, 8, f"Rent : Rs. {customer['rent']}", ln=True)
    pdf.cell(0, 8, f"Food : Rs. {customer['food']}", ln=True)
    pdf.cell(0, 8, f"Transport : Rs. {customer['transport']}", ln=True)
    pdf.cell(0, 8, f"Shopping : Rs. {customer['shopping']}", ln=True)
    pdf.cell(0, 8, f"Entertainment : Rs. {customer['entertainment']}", ln=True)
    pdf.cell(0, 8, f"EMI : Rs. {customer['emi']}", ln=True)
    pdf.cell(0, 8, f"Investment : Rs. {customer['investment']}", ln=True)

    pdf.ln(5)

    # ----------------------------
    # Generated Time
    # ----------------------------

    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, "Report Generated On", ln=True)

    pdf.set_font("Helvetica", "", 12)

    pdf.cell(
        0,
        8,
        datetime.now().strftime("%d-%m-%Y %H:%M"),
        ln=True,
    )

    pdf.output(filename)

    return filename