import sqlite3
import pandas as pd
from pathlib import Path

# ==========================================
# SQL QUERY EXECUTION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = BASE_DIR / "data" / "banking.db"

SQL_DIR = BASE_DIR / "sql"

REPORT_DIR = BASE_DIR / "reports" / "sql"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Check database availability
if not DB_PATH.exists():
    raise FileNotFoundError("Banking database not found")

# Connect to database
con = sqlite3.connect(DB_PATH)

print("Database connected successfully!")


def run_sql_file(filename):

    file_path = SQL_DIR / filename

    print("\n" + "=" * 60)
    print("EXECUTING:", filename)
    print("=" * 60)

    sql_content = file_path.read_text(encoding="utf-8")

    queries = sql_content.split(";")

    query_number = 0

    for query in queries:

        # Remove SQL comments
        query = "\n".join(
            line for line in query.splitlines()
            if not line.strip().startswith("--")
        ).strip()

        if not query:
            continue

        query_number += 1

        print(f"\n=== QUERY {query_number} ===")

        result = pd.read_sql_query(query, con)

        print(result.to_string(index=False))

        # Save query results
        output_file = (
            REPORT_DIR /
            f"{file_path.stem}_query_{query_number}.csv"
        )

        result.to_csv(output_file, index=False)

        print("\nReport saved:", output_file.name)

    print(f"\nTotal queries executed: {query_number}")


# Execute all SQL analysis files
try:
    run_sql_file("basic_analysis.sql")
    run_sql_file("intermediate_analysis.sql")
    run_sql_file("advanced_analysis.sql")

finally:
    con.close()
    print("\nDatabase connection closed.")

print("\n=== SQL ANALYSIS COMPLETED ===")