import pandas as pd
import numpy as np
from pathlib import Path

# Step 1: Define dataset path
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "raw" / "financial_loan.csv"

# Step 2: Load dataset
df = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully!")

# Step 3: Dataset dimensions
print("\n=== DATASET SHAPE ===")
print(df.shape)

# Step 4: Column names
print("\n=== COLUMN NAMES ===")
print(df.columns.tolist())

# Step 5: Display first five records
print("\n=== FIRST FIVE RECORDS ===")
print(df.head().to_string())

# Step 6: Dataset information
print("\n=== DATASET INFORMATION ===")
df.info()

# Step 7: Check missing values
print("\n=== MISSING VALUES ===")
print(df.isnull().sum())

# Step 8: Check duplicate records
print("\n=== DUPLICATE RECORDS ===")
print(df.duplicated().sum())

# Step 9: Statistical summary
print("\n=== STATISTICAL SUMMARY ===")
print(df.describe().to_string())

# Step 10: Loan status distribution
print("\n=== LOAN STATUS DISTRIBUTION ===")
print(df["loan_status"].value_counts())

# ==========================================
# PHASE 3: DATA CLEANING AND PREPROCESSING
# ==========================================

print("\n=== DATA CLEANING STARTED ===")

original_rows = len(df)
original_columns = len(df.columns)

# 1. Remove duplicate records
duplicate_count = df.duplicated().sum()

df = df.drop_duplicates().copy()
df = df.reset_index(drop=True)

print("\nDuplicates removed:", duplicate_count)
print("Remaining records:", len(df))


# 2. Handle missing employment information
df["emp_length"] = df["emp_length"].fillna("Unknown")
df["emp_title"] = df["emp_title"].fillna("Unknown")


# 3. Handle missing annual income
df["income_imputed"] = df["annual_income"].isna()

median_income = df["annual_income"].median()

df["annual_income"] = df["annual_income"].fillna(
    median_income
)

print("\nMedian annual income:", round(median_income, 2))
print("Income values imputed:", df["income_imputed"].sum())


# 4. Convert date columns
date_columns = [
    "issue_date",
    "last_credit_pull_date",
    "last_payment_date",
    "next_payment_date"
]

for col in date_columns:
    df[col] = pd.to_datetime(
        df[col],
        format="%Y-%m-%d",
        errors="coerce"
    )

print("\nDate columns converted successfully")


# 5. Standardize text columns
text_columns = [
    "address_state",
    "application_type",
    "emp_length",
    "emp_title",
    "grade",
    "home_ownership",
    "loan_status",
    "purpose",
    "sub_grade",
    "term",
    "verification_status"
]

for col in text_columns:
    df[col] = df[col].str.strip()

df["address_state"] = df["address_state"].str.upper()
df["grade"] = df["grade"].str.upper()
df["sub_grade"] = df["sub_grade"].str.upper()

print("\nText columns standardized")


# 6. Validate financial values
invalid_records = (
    (df["loan_amount"] <= 0) |
    (df["annual_income"] <= 0) |
    (df["int_rate"] < 0) |
    (df["int_rate"] > 1) |
    (df["dti"] < 0) |
    (df["installment"] <= 0) |
    (df["total_payment"] < 0)
)

print("\nInvalid financial records:", invalid_records.sum())

# Stop instead of silently deleting invalid records
if invalid_records.any():
    raise ValueError("Invalid financial records found")

# Check uniqueness of loan IDs
assert df["id"].is_unique, "Duplicate loan IDs found"

# Check required dates
assert df["issue_date"].notna().all(), "Invalid issue dates"

print("Data validation completed")


# ==========================================
# FEATURE ENGINEERING
# ==========================================

# 7. Extract year and month
df["issue_year"] = df["issue_date"].dt.year
df["issue_month"] = df["issue_date"].dt.month
df["month_name"] = df["issue_date"].dt.month_name()
df["year_month"] = df["issue_date"].dt.strftime("%Y-%m")


# 8. Convert loan term into numeric format
df["term_months"] = (
    df["term"]
    .str.extract(r"(\d+)")[0]
    .astype("Int64")
)


# 9. Convert interest rate and DTI into percentages
df["interest_rate_pct"] = (
    df["int_rate"] * 100
).round(2)

df["dti_pct"] = (
    df["dti"] * 100
).round(2)


# 10. Create loan performance category
df["loan_category"] = df["loan_status"].map({
    "Fully Paid": "Good Loan",
    "Current": "Good Loan",
    "Charged Off": "Bad Loan"
})


# 11. Create charged-off loan flag
df["default_flag"] = (
    df["loan_status"] == "Charged Off"
).astype(int)


# 12. Create income categories
df["income_category"] = pd.cut(
    df["annual_income"],
    bins=[0, 30000, 60000, 100000, np.inf],
    labels=[
        "Low Income",
        "Middle Income",
        "Upper Middle Income",
        "High Income"
    ],
    include_lowest=True
)


# 13. Create DTI risk categories
df["dti_risk_category"] = pd.cut(
    df["dti_pct"],
    bins=[0, 20, 35, np.inf],
    labels=[
        "Low Risk",
        "Moderate Risk",
        "High Risk"
    ],
    include_lowest=True
)


# 14. Create loan amount categories
df["loan_amount_category"] = pd.cut(
    df["loan_amount"],
    bins=[0, 10000, 20000, 30000, np.inf],
    labels=[
        "Small Loan",
        "Medium Loan",
        "Large Loan",
        "Very Large Loan"
    ],
    include_lowest=True
)


# 15. Calculate payment-to-funded ratio
df["payment_to_funded_pct"] = (
    df["total_payment"] / df["loan_amount"] * 100
).round(2)


# 16. Calculate loan-to-income ratio
df["loan_to_income_pct"] = (
    df["loan_amount"] / df["annual_income"] * 100
).round(2)


# ==========================================
# FINAL DATA QUALITY CHECK
# ==========================================

print("\n=== CLEANED DATASET SHAPE ===")
print(df.shape)

print("\n=== REMAINING MISSING VALUES ===")
print(df.isnull().sum())

print("\n=== REMAINING DUPLICATES ===")
print(df.duplicated().sum())

print("\n=== MISSING NEXT PAYMENT DATES BY STATUS ===")
print(
    df.groupby("loan_status")["next_payment_date"]
    .apply(lambda x: x.isna().sum())
)

print("\n=== CLEANED LOAN STATUS DISTRIBUTION ===")
print(df["loan_status"].value_counts())

print("\n=== LOAN CATEGORY DISTRIBUTION ===")
print(df["loan_category"].value_counts())

print("\n=== DTI RISK DISTRIBUTION ===")
print(df["dti_risk_category"].value_counts())

print("\n=== INCOME CATEGORY DISTRIBUTION ===")
print(df["income_category"].value_counts())


# ==========================================
# SAVE CLEANED DATASET
# ==========================================

OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_PATH = OUTPUT_DIR / "financial_loan_cleaned.csv"

df.to_csv(OUTPUT_PATH, index=False)

print("\nCleaned dataset saved successfully!")
print("File location:", OUTPUT_PATH)


# ==========================================
# SAVE DATA QUALITY REPORT
# ==========================================

REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

quality_report = pd.DataFrame({
    "Metric": [
        "Original Records",
        "Duplicate Records Removed",
        "Cleaned Records",
        "Original Columns",
        "Final Columns",
        "New Columns Created",
        "Remaining Duplicates",
        "Remaining Missing Values",
        "Income Values Imputed",
        "Missing Next Payment Dates",
        "Invalid Financial Records"
    ],
    "Value": [
        original_rows,
        duplicate_count,
        len(df),
        original_columns,
        len(df.columns),
        len(df.columns) - original_columns,
        df.duplicated().sum(),
        df.isnull().sum().sum(),
        df["income_imputed"].sum(),
        df["next_payment_date"].isna().sum(),
        invalid_records.sum()
    ]
})

quality_report.to_csv(
    REPORT_DIR / "data_quality_report.csv",
    index=False
)

print("\n=== DATA QUALITY REPORT ===")
print(quality_report.to_string(index=False))

print("\nData quality report saved successfully!")
print("\n=== DATA CLEANING COMPLETED ===")