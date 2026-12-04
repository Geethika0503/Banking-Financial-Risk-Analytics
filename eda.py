import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# PHASE 4: EXPLORATORY DATA ANALYSIS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = (
    BASE_DIR / "data" / "processed"
    / "financial_loan_cleaned.csv"
)

# Load cleaned dataset
df = pd.read_csv(DATA_PATH, parse_dates=["issue_date"])

print("Cleaned dataset loaded successfully!")
print("Dataset shape:", df.shape)

# Create output directories
IMAGE_DIR = BASE_DIR / "images"
REPORT_DIR = BASE_DIR / "reports"

IMAGE_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(exist_ok=True)

# ==========================================
# KEY PERFORMANCE INDICATORS
# ==========================================

total_loans = df["id"].nunique()

total_customers = df["member_id"].nunique()

total_funded_amount = df["loan_amount"].sum()

total_amount_received = df["total_payment"].sum()

average_loan_amount = df["loan_amount"].mean()

average_interest_rate = df["int_rate"].mean() * 100

average_dti = df["dti"].mean() * 100

average_annual_income = df["annual_income"].mean()

good_loans = (df["loan_category"] == "Good Loan").sum()

bad_loans = (df["loan_category"] == "Bad Loan").sum()

good_loan_pct = good_loans / total_loans * 100

bad_loan_pct = bad_loans / total_loans * 100

payment_to_funded_pct = (
    total_amount_received / total_funded_amount * 100
)

# ==========================================
# DISPLAY KPI RESULTS
# ==========================================

print("\n=== FINANCIAL KPIs ===")

print(f"Total Loan Applications: {total_loans:,}")

print(f"Total Unique Customers: {total_customers:,}")

print(f"Total Funded Amount: ${total_funded_amount:,.2f}")

print(f"Total Amount Received: ${total_amount_received:,.2f}")

print(f"Average Loan Amount: ${average_loan_amount:,.2f}")

print(f"Average Interest Rate: {average_interest_rate:.2f}%")

print(f"Average DTI: {average_dti:.2f}%")

print(f"Average Annual Income: ${average_annual_income:,.2f}")

print(f"Good Loans: {good_loans:,}")

print(f"Bad Loans: {bad_loans:,}")

print(f"Good Loan Percentage: {good_loan_pct:.2f}%")

print(f"Bad Loan Percentage: {bad_loan_pct:.2f}%")

print(f"Payment-to-Funded Ratio: {payment_to_funded_pct:.2f}%")

# ==========================================
# SAVE KPI REPORT
# ==========================================

kpi_report = pd.DataFrame({
    "Metric": [
        "Total Loan Applications",
        "Total Unique Customers",
        "Total Funded Amount",
        "Total Amount Received",
        "Average Loan Amount",
        "Average Interest Rate (%)",
        "Average DTI (%)",
        "Average Annual Income",
        "Good Loans",
        "Bad Loans",
        "Good Loan Percentage",
        "Bad Loan Percentage",
        "Payment-to-Funded Ratio (%)"
    ],
    "Value": [
        total_loans,
        total_customers,
        total_funded_amount,
        total_amount_received,
        average_loan_amount,
        average_interest_rate,
        average_dti,
        average_annual_income,
        good_loans,
        bad_loans,
        good_loan_pct,
        bad_loan_pct,
        payment_to_funded_pct
    ]
})

kpi_report["Value"] = kpi_report["Value"].round(2)

kpi_report.to_csv(
    REPORT_DIR / "financial_kpis.csv",
    index=False
)

print("\nFinancial KPI report saved successfully!")

# ==========================================
# EDA VISUALIZATIONS
# ==========================================

print("\n=== GENERATING EDA VISUALIZATIONS ===")

sns.set_theme(style="whitegrid")

plt.rcParams["figure.dpi"] = 120
plt.rcParams["font.size"] = 11

# Function to save charts
def save_chart(filename):
    plt.tight_layout()
    plt.savefig(
        IMAGE_DIR / filename,
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()
    print(f"Chart saved: {filename}")


# ==========================================
# 1. LOAN STATUS DISTRIBUTION
# ==========================================

plt.figure(figsize=(9, 5))

status_counts = df["loan_status"].value_counts()

sns.barplot(
    x=status_counts.index,
    y=status_counts.values,
    hue=status_counts.index,
    palette=["#2563eb", "#16a34a", "#dc2626"],
    legend=False
)

plt.title("Loan Status Distribution")
plt.xlabel("Loan Status")
plt.ylabel("Number of Loans")

save_chart("01_loan_status_distribution.png")


# ==========================================
# 2. GOOD VS BAD LOANS
# ==========================================

plt.figure(figsize=(8, 6))

category_counts = df["loan_category"].value_counts()

plt.pie(
    category_counts.values,
    labels=category_counts.index,
    autopct="%1.2f%%",
    colors=["#16a34a", "#dc2626"],
    startangle=90,
    wedgeprops={"width": 0.4}
)

plt.title("Good Loans vs Bad Loans")

save_chart("02_good_vs_bad_loans.png")


# ==========================================
# 3. MONTHLY FUNDED AMOUNT
# ==========================================

monthly = (
    df.groupby("year_month")["loan_amount"]
    .sum()
    .sort_index()
)

plt.figure(figsize=(14, 6))

plt.plot(
    pd.to_datetime(monthly.index),
    monthly.values / 1_000_000,
    color="#2563eb",
    marker="o",
    markersize=3
)

plt.title("Monthly Loan Funding Trend")
plt.xlabel("Month")
plt.ylabel("Funded Amount ($ Millions)")
plt.xticks(rotation=45)

save_chart("03_monthly_funded_amount.png")


# ==========================================
# 4. YEARLY LENDING TRENDS
# ==========================================

yearly = (
    df.groupby("issue_year")["loan_amount"]
    .sum()
)

plt.figure(figsize=(9, 5))

sns.barplot(
    x=yearly.index,
    y=yearly.values / 1_000_000,
    color="#2563eb"
)

plt.title("Yearly Loan Funding Trend")
plt.xlabel("Year")
plt.ylabel("Funded Amount ($ Millions)")

save_chart("04_yearly_lending_trends.png")


# ==========================================
# 5. LOAN PURPOSE ANALYSIS
# ==========================================

purpose = (
    df.groupby("purpose")["loan_amount"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(11, 7))

sns.barplot(
    x=purpose.values / 1_000_000,
    y=purpose.index,
    color="#0d9488"
)

plt.title("Funded Amount by Loan Purpose")
plt.xlabel("Funded Amount ($ Millions)")
plt.ylabel("Loan Purpose")

save_chart("05_loan_purpose_analysis.png")


# ==========================================
# 6. LOAN GRADE RISK ANALYSIS
# ==========================================

grade_risk = (
    df.groupby("grade")["default_flag"]
    .mean() * 100
)

plt.figure(figsize=(9, 5))

sns.barplot(
    x=grade_risk.index,
    y=grade_risk.values,
    color="#dc2626"
)

plt.title("Charged-Off Loan Rate by Grade")
plt.xlabel("Loan Grade")
plt.ylabel("Charged-Off Loan Rate (%)")

save_chart("06_loan_grade_risk.png")


# ==========================================
# 7. INTEREST RATE DISTRIBUTION
# ==========================================

plt.figure(figsize=(10, 5))

sns.histplot(
    df["interest_rate_pct"],
    bins=30,
    kde=True,
    color="#2563eb"
)

plt.title("Interest Rate Distribution")
plt.xlabel("Interest Rate (%)")
plt.ylabel("Number of Loans")

save_chart("07_interest_rate_distribution.png")


# ==========================================
# 8. DTI RISK ANALYSIS
# ==========================================

dti_risk = (
    df.groupby("dti_risk_category")["default_flag"]
    .mean()
    .reindex(["Low Risk", "Moderate Risk", "High Risk"])
    * 100
)

plt.figure(figsize=(9, 5))

sns.barplot(
    x=dti_risk.index,
    y=dti_risk.values,
    hue=dti_risk.index,
    palette=["#16a34a", "#eab308", "#dc2626"],
    legend=False
)

plt.title("Charged-Off Loan Rate by DTI Category")
plt.xlabel("DTI Risk Category")
plt.ylabel("Charged-Off Loan Rate (%)")

save_chart("08_dti_risk_analysis.png")


# ==========================================
# 9. INCOME SEGMENTATION
# ==========================================

income_counts = (
    df["income_category"]
    .value_counts()
    .reindex([
        "Low Income",
        "Middle Income",
        "Upper Middle Income",
        "High Income"
    ])
)

plt.figure(figsize=(10, 5))

sns.barplot(
    x=income_counts.index,
    y=income_counts.values,
    color="#7c3aed"
)

plt.title("Loan Distribution by Income Category")
plt.xlabel("Income Category")
plt.ylabel("Number of Loans")
plt.xticks(rotation=15)

save_chart("09_income_segmentation.png")


# ==========================================
# 10. STATE-WISE LOAN ANALYSIS
# ==========================================

state_funding = (
    df.groupby("address_state")["loan_amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=state_funding.values / 1_000_000,
    y=state_funding.index,
    color="#0891b2"
)

plt.title("Top 10 States by Funded Amount")
plt.xlabel("Funded Amount ($ Millions)")
plt.ylabel("State")

save_chart("10_state_wise_analysis.png")


# ==========================================
# 11. LOAN AMOUNT DISTRIBUTION
# ==========================================

plt.figure(figsize=(10, 5))

sns.histplot(
    df["loan_amount"],
    bins=30,
    kde=True,
    color="#0d9488"
)

plt.title("Loan Amount Distribution")
plt.xlabel("Loan Amount ($)")
plt.ylabel("Number of Loans")

save_chart("11_loan_amount_distribution.png")


# ==========================================
# 12. CORRELATION HEATMAP
# ==========================================

financial_columns = [
    "annual_income",
    "loan_amount",
    "total_payment",
    "installment",
    "interest_rate_pct",
    "dti_pct",
    "total_acc",
    "default_flag"
]

correlation = df[financial_columns].corr()

plt.figure(figsize=(11, 8))

sns.heatmap(
    correlation,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    center=0,
    vmin=-1,
    vmax=1,
    linewidths=0.5
)

plt.title("Financial Variables Correlation Heatmap")

save_chart("12_correlation_heatmap.png")


print("\n=== ALL EDA VISUALIZATIONS COMPLETED ===")
print("Charts saved in:", IMAGE_DIR)