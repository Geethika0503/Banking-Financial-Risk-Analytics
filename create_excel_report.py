import pandas as pd
from pathlib import Path

# ==========================================
# BANKING FINANCIAL EXCEL REPORT
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = (
    BASE_DIR / "data" / "processed"
    / "financial_loan_cleaned.csv"
)

SQL_DIR = BASE_DIR / "reports" / "sql"

EXCEL_DIR = BASE_DIR / "excel"
EXCEL_DIR.mkdir(exist_ok=True)

OUTPUT_PATH = EXCEL_DIR / "banking_financial_report.xlsx"

# 1. Load cleaned dataset
df = pd.read_csv(DATA_PATH)

print("Cleaned dataset loaded successfully!")
print("Dataset shape:", df.shape)

# 2. Load SQL reports
reports = {
    "Loan Status": "basic_analysis_query_2.csv",
    "Monthly Trends": "advanced_analysis_query_2.csv",
    "Yearly Trends": "basic_analysis_query_3.csv",
    "Grade Risk": "advanced_analysis_query_4.csv",
    "Income Analysis": "intermediate_analysis_query_3.csv",
    "Purpose Analysis": "intermediate_analysis_query_4.csv",
    "State Analysis": "advanced_analysis_query_1.csv",
    "Top Customers": "advanced_analysis_query_5.csv"
}

report_data = {
    sheet: pd.read_csv(SQL_DIR / filename)
    for sheet, filename in reports.items()
}

print("SQL reports loaded successfully!")

# 3. Create Excel workbook
with pd.ExcelWriter(
    OUTPUT_PATH,
    engine="xlsxwriter"
) as writer:

    workbook = writer.book

    # ======================================
    # FORMATTING
    # ======================================

    title_format = workbook.add_format({
        "bold": True,
        "font_size": 22,
        "font_color": "#FFFFFF",
        "bg_color": "#17365D",
        "align": "center",
        "valign": "vcenter"
    })

    subtitle_format = workbook.add_format({
        "italic": True,
        "font_color": "#64748B",
        "align": "center"
    })

    header_format = workbook.add_format({
        "bold": True,
        "bg_color": "#17365D",
        "font_color": "#FFFFFF",
        "border": 1,
        "text_wrap": True,
        "valign": "vcenter"
    })

    label_format = workbook.add_format({
        "bold": True,
        "bg_color": "#E8F0F8",
        "border": 1
    })

    number_format = workbook.add_format({
        "num_format": "#,##0",
        "border": 1
    })

    currency_format = workbook.add_format({
        "num_format": "$#,##0.00",
        "border": 1
    })

    percentage_format = workbook.add_format({
        "num_format": "0.00%",
        "border": 1
    })

    decimal_pct_format = workbook.add_format({
        "num_format": '0.00"%"'
    })

    currency_column = workbook.add_format({
        "num_format": "$#,##0.00"
    })

    # ======================================
    # 4. EXECUTIVE SUMMARY
    # ======================================

    summary = workbook.add_worksheet(
        "Executive Summary"
    )

    writer.sheets["Executive Summary"] = summary

    summary.hide_gridlines(2)

    summary.merge_range(
        "B2:L3",
        "BANKING FINANCIAL RISK ANALYTICS",
        title_format
    )

    summary.merge_range(
        "B4:L4",
        "Synthetic Loan Portfolio | 2017 - 2021 | USD",
        subtitle_format
    )

    summary.set_column("A:A", 3)
    summary.set_column("B:B", 30)
    summary.set_column("C:C", 23)
    summary.set_column("D:L", 13)

    summary.write("B6", "Financial KPI", header_format)
    summary.write("C6", "Value", header_format)

    # Excel formulas with cached Python results

    kpis = [
        (
            "Total Loans",
            "=COUNTA(LoanData[id])",
            len(df),
            number_format
        ),
        (
            "Unique Customers",
            None,
            df["member_id"].nunique(),
            number_format
        ),
        (
            "Total Funded Amount",
            "=SUM(LoanData[loan_amount])",
            df["loan_amount"].sum(),
            currency_format
        ),
        (
            "Total Received Amount",
            "=SUM(LoanData[total_payment])",
            df["total_payment"].sum(),
            currency_format
        ),
        (
            "Average Loan Amount",
            "=AVERAGE(LoanData[loan_amount])",
            df["loan_amount"].mean(),
            currency_format
        ),
        (
            "Average Interest Rate",
            "=AVERAGE(LoanData[int_rate])",
            df["int_rate"].mean(),
            percentage_format
        ),
        (
            "Average DTI",
            "=AVERAGE(LoanData[dti])",
            df["dti"].mean(),
            percentage_format
        ),
        (
            "Good Loans",
            '=COUNTIF(LoanData[loan_category],"Good Loan")',
            (df["loan_category"] == "Good Loan").sum(),
            number_format
        ),
        (
            "Bad Loans",
            '=COUNTIF(LoanData[loan_category],"Bad Loan")',
            (df["loan_category"] == "Bad Loan").sum(),
            number_format
        ),
        (
            "Good Loan Percentage",
            "=C14/C7",
            (df["loan_category"] == "Good Loan").mean(),
            percentage_format
        ),
        (
            "Bad Loan Percentage",
            "=C15/C7",
            (df["loan_category"] == "Bad Loan").mean(),
            percentage_format
        ),
        (
            "Payment-to-Funded Ratio",
            "=C10/C9",
            df["total_payment"].sum() /
            df["loan_amount"].sum(),
            percentage_format
        )
    ]

    for row, (label, formula, value, fmt) in enumerate(
        kpis, start=6
    ):

        summary.write(row, 1, label, label_format)

        if formula:
            summary.write_formula(
                row, 2, formula, fmt, float(value)
            )
        else:
            summary.write_number(
                row, 2, float(value), fmt
            )

    print("Worksheet created: Executive Summary")

    # ======================================
    # 5. CLEANED LOAN DATA
    # ======================================

    df.to_excel(
        writer,
        sheet_name="Loan Data",
        index=False
    )

    loan_sheet = writer.sheets["Loan Data"]

    loan_sheet.freeze_panes(1, 2)

    loan_sheet.add_table(
        0, 0,
        len(df), len(df.columns) - 1,
        {
            "name": "LoanData",
            "style": "Table Style Medium 2",
            "columns": [
                {"header": col}
                for col in df.columns
            ]
        }
    )

    loan_sheet.set_column(
        0, len(df.columns) - 1, 19
    )

    print("Worksheet created: Loan Data")

    # ======================================
    # 6. SQL REPORT WORKSHEETS
    # ======================================

    for sheet_name, data in report_data.items():

        data.to_excel(
            writer,
            sheet_name=sheet_name,
            index=False
        )

        worksheet = writer.sheets[sheet_name]

        worksheet.hide_gridlines(2)
        worksheet.freeze_panes(1, 0)

        worksheet.add_table(
            0, 0,
            len(data), len(data.columns) - 1,
            {
                "style": "Table Style Medium 2",
                "columns": [
                    {"header": col}
                    for col in data.columns
                ]
            }
        )

        worksheet.set_row(0, 32)

        for col_num, column in enumerate(data.columns):

            width = max(
                len(column) + 3,
                data[column].astype(str).str.len().max() + 2,
                16
            )

            width = min(width, 35)

            if any(
                word in column
                for word in [
                    "funded", "received",
                    "loan_amount", "annual_income",
                    "funding"
                ]
            ) and not column.endswith("_pct") \
              and column != "funding_rank":

                worksheet.set_column(
                    col_num, col_num,
                    width, currency_column
                )

            elif (
                column.endswith("_pct")
                or column.endswith("_rate")
                or column == "avg_dti"
            ):

                worksheet.set_column(
                    col_num, col_num,
                    width, decimal_pct_format
                )

            else:
                worksheet.set_column(
                    col_num, col_num, width
                )

            if (
                "charged_off_rate" in column
                and column != "portfolio_charged_off_rate"
            ):

                worksheet.conditional_format(
                    1, col_num,
                    len(data), col_num,
                    {
                        "type": "3_color_scale",
                        "min_color": "#63BE7B",
                        "mid_color": "#FFEB84",
                        "max_color": "#F8696B"
                    }
                )

            if column == "mom_growth_pct":

                worksheet.conditional_format(
                    1, col_num,
                    len(data), col_num,
                    {
                        "type": "data_bar",
                        "bar_color": "#4472C4",
                        "bar_negative_color": "#DC2626"
                    }
                )

        print("Worksheet created:", sheet_name)

    # ======================================
    # 7. EXECUTIVE DASHBOARD CHARTS
    # ======================================

    # Chart 1: Loan status distribution

    status_chart = workbook.add_chart({
        "type": "doughnut"
    })

    status_chart.add_series({
        "name": "Loan Status",
        "categories": ["Loan Status", 1, 0, 3, 0],
        "values": ["Loan Status", 1, 1, 3, 1],
        "points": [
            {"fill": {"color": "#4472C4"}},
            {"fill": {"color": "#16A34A"}},
            {"fill": {"color": "#DC2626"}}
        ],
        "data_labels": {
            "percentage": True
        }
    })

    status_chart.set_title({
        "name": "Loan Status Distribution"
    })

    status_chart.set_legend({
        "position": "bottom"
    })

    status_chart.set_size({
        "width": 570,
        "height": 320
    })

    summary.insert_chart("E6", status_chart)

    # Chart 2: Monthly funding trend

    monthly_chart = workbook.add_chart({
        "type": "line"
    })

    monthly_chart.add_series({
        "name": "Monthly Funding",
        "categories": [
            "Monthly Trends", 1, 0,
            len(report_data["Monthly Trends"]), 0
        ],
        "values": [
            "Monthly Trends", 1, 2,
            len(report_data["Monthly Trends"]), 2
        ],
        "line": {
            "color": "#2563EB",
            "width": 2
        }
    })

    monthly_chart.set_title({
        "name": "Monthly Loan Funding Trend"
    })

    monthly_chart.set_y_axis({
        "num_format": '$0.0,,"M"'
    })

    monthly_chart.set_x_axis({
        "interval_unit": 6
    })

    monthly_chart.set_legend({
        "none": True
    })

    monthly_chart.set_size({
        "width": 570,
        "height": 320
    })

    summary.insert_chart("B25", monthly_chart)

    # Chart 3: Grade risk comparison

    risk_chart = workbook.add_chart({
        "type": "column"
    })

    risk_chart.add_series({
        "name": "Charge-off Rate",
        "categories": ["Grade Risk", 1, 0, 7, 0],
        "values": ["Grade Risk", 1, 3, 7, 3],
        "fill": {"color": "#DC2626"},
        "data_labels": {
            "value": True,
            "num_format": '0.0"%"'
        }
    })

    risk_chart.set_title({
        "name": "Charge-off Rate by Loan Grade"
    })

    risk_chart.set_y_axis({
        "num_format": '0"%"',
        "min": 0
    })

    risk_chart.set_legend({
        "none": True
    })

    risk_chart.set_size({
        "width": 570,
        "height": 320
    })

    summary.insert_chart("J25", risk_chart)

    # Chart 4: Loan purpose analysis

    purpose_chart = workbook.add_chart({
        "type": "bar"
    })

    purpose_chart.add_series({
        "name": "Funded Amount",
        "categories": [
            "Purpose Analysis", 1, 0,
            len(report_data["Purpose Analysis"]), 0
        ],
        "values": [
            "Purpose Analysis", 1, 4,
            len(report_data["Purpose Analysis"]), 4
        ],
        "fill": {"color": "#0D9488"}
    })

    purpose_chart.set_title({
        "name": "Funding by Loan Purpose"
    })

    purpose_chart.set_x_axis({
        "num_format": '$0,,"M"'
    })

    purpose_chart.set_legend({
        "none": True
    })

    purpose_chart.set_size({
        "width": 570,
        "height": 320
    })

    summary.insert_chart("B43", purpose_chart)

    summary.activate()

    print("Executive dashboard charts created!")

print("\n=== EXCEL REPORT COMPLETED ===")
print("Total worksheets: 10")
print("Dashboard charts: 4")
print("Report saved at:", OUTPUT_PATH)