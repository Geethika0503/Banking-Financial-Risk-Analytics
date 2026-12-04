import pandas as pd
import sqlite3
from pathlib import Path

# ==========================================
# PHASE 5: DATABASE CREATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = (
    BASE_DIR / "data" / "processed"
    / "financial_loan_cleaned.csv"
)

DB_PATH = BASE_DIR / "data" / "banking.db"


# 1. Load cleaned dataset
df = pd.read_csv(DATA_PATH)

print("Cleaned dataset loaded successfully!")
print("Dataset shape:", df.shape)


# 2. Connect to SQLite database
con = sqlite3.connect(DB_PATH)

print("\nDatabase connection established!")


# 3. Create financial_loans table
df.to_sql(
    "financial_loans",
    con,
    if_exists="replace",
    index=False
)

print("\nFinancial loans table created successfully!")


# 4. Create indexes
con.execute("""
    CREATE UNIQUE INDEX IF NOT EXISTS idx_loan_id
    ON financial_loans(id)
""")

con.execute("""
    CREATE INDEX IF NOT EXISTS idx_member_id
    ON financial_loans(member_id)
""")

con.execute("""
    CREATE INDEX IF NOT EXISTS idx_loan_status
    ON financial_loans(loan_status)
""")

con.execute("""
    CREATE INDEX IF NOT EXISTS idx_issue_date
    ON financial_loans(issue_date)
""")

con.execute("""
    CREATE INDEX IF NOT EXISTS idx_grade
    ON financial_loans(grade)
""")

con.commit()

print("Database indexes created successfully!")


# 5. Verify database tables
print("\n=== DATABASE TABLES ===")

tables = pd.read_sql_query("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
""", con)

print(tables.to_string(index=False))


# 6. Verify total records
print("\n=== TOTAL RECORDS ===")

result = pd.read_sql_query("""
    SELECT COUNT(*) AS total_records
    FROM financial_loans
""", con)

print(result.to_string(index=False))


# 7. Display table schema
print("\n=== TABLE SCHEMA ===")

schema = pd.read_sql_query("""
    PRAGMA table_info(financial_loans)
""", con)

print(schema[["name", "type"]].to_string(index=False))


# 8. Verify financial KPIs
print("\n=== SQL FINANCIAL KPIs ===")

kpis = pd.read_sql_query("""
    SELECT
        COUNT(*) AS total_loans,
        COUNT(DISTINCT member_id) AS total_customers,
        ROUND(SUM(loan_amount), 2) AS total_funded,
        ROUND(SUM(total_payment), 2) AS total_received,
        ROUND(AVG(int_rate) * 100, 2) AS avg_interest_rate,
        ROUND(AVG(dti) * 100, 2) AS avg_dti
    FROM financial_loans
""", con)

print(kpis.to_string(index=False))


# 9. Close database connection
con.close()

print("\nDatabase connection closed.")
print("Database saved at:", DB_PATH)

print("\n=== DATABASE CREATION COMPLETED ===")