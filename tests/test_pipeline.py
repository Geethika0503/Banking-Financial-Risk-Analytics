import pandas as pd
import sqlite3
import pytest
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = (
    BASE_DIR / "data" / "processed" /
    "financial_loan_cleaned.csv"
)

DB_PATH = BASE_DIR / "data" / "banking.db"


@pytest.fixture(scope="module")
def df():
    return pd.read_csv(DATA_PATH)


# Test 1: Dataset exists
def test_dataset_exists():
    assert DATA_PATH.exists()


# Test 2: Dataset dimensions
def test_dataset_shape(df):
    assert df.shape == (49800, 39)


# Test 3: No duplicate records
def test_no_duplicates(df):
    assert df.duplicated().sum() == 0


# Test 4: Unique loan IDs
def test_unique_loan_ids(df):
    assert df["id"].is_unique
    assert df["id"].notna().all()


# Test 5: No missing annual income
def test_annual_income(df):
    assert df["annual_income"].notna().all()
    assert (df["annual_income"] > 0).all()


# Test 6: Valid loan amounts
def test_loan_amount(df):
    assert (df["loan_amount"] > 0).all()


# Test 7: Valid interest rates
def test_interest_rate(df):
    assert df["int_rate"].between(0, 1).all()


# Test 8: Valid DTI values
def test_dti(df):
    assert (df["dti"] >= 0).all()


# Test 9: Valid loan statuses
def test_loan_status(df):
    valid_statuses = [
        "Current",
        "Fully Paid",
        "Charged Off"
    ]

    assert df["loan_status"].isin(valid_statuses).all()


# Test 10: Good and bad loan counts
def test_loan_categories(df):
    good_loans = (
        df["loan_category"] == "Good Loan"
    ).sum()

    bad_loans = (
        df["loan_category"] == "Bad Loan"
    ).sum()

    assert good_loans == 43667
    assert bad_loans == 6133
    assert good_loans + bad_loans == len(df)


# Test 11: Total funded amount
def test_total_funded(df):
    assert df["loan_amount"].sum() == pytest.approx(
        752719650.00, abs=0.01, rel=0
    )


# Test 12: Total amount received
def test_total_received(df):
    assert df["total_payment"].sum() == pytest.approx(
        585541834.70, abs=0.01, rel=0
    )


# Test 13: Bad loan percentage
def test_bad_loan_percentage(df):
    bad_pct = df["default_flag"].mean() * 100

    assert round(bad_pct, 2) == 12.32


# Test 14: Database exists
def test_database_exists():
    assert DB_PATH.exists()


# Test 15: Python and SQL consistency
def test_sql_consistency(df):
    assert DB_PATH.exists()

    con = sqlite3.connect(DB_PATH)

    try:
        result = pd.read_sql_query("""
            SELECT
                COUNT(*) AS total_loans,
                COUNT(DISTINCT member_id) AS total_customers,
                SUM(loan_amount) AS total_funded,
                SUM(total_payment) AS total_received
            FROM financial_loans
        """, con)

    finally:
        con.close()

    assert result.loc[0, "total_loans"] == len(df)

    assert result.loc[0, "total_customers"] == (
        df["member_id"].nunique()
    )

    assert result.loc[0, "total_funded"] == pytest.approx(
        df["loan_amount"].sum(), abs=0.01, rel=0
    )

    assert result.loc[0, "total_received"] == pytest.approx(
        df["total_payment"].sum(), abs=0.01, rel=0
    )