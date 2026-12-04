# Banking Loan Performance & Financial Risk Analytics

## 1. Project Overview

An end-to-end financial data analytics and business intelligence project designed to analyze banking loan performance, customer behaviour, repayment patterns and credit risk.

This project integrates Python, SQL, Microsoft Excel and Power BI to transform raw financial data into meaningful business insights and interactive dashboards that support data-driven decision-making.

## 2. Project Objectives

- Analyze overall banking loan portfolio performance.
- Evaluate loan repayment patterns and charge-off rates.
- Identify high-risk borrower segments.
- Analyze customer income, employment and home ownership.
- Evaluate geographical lending patterns and loan purposes.
- Develop interactive Power BI dashboards.
- Automate financial reporting and data quality validation.

## 3. Technologies and Tools

| Technology | Application |
|---|---|
| Python | Data processing and automation |
| Pandas | Data cleaning and transformation |
| NumPy | Numerical calculations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SQL | Financial analysis and reporting |
| SQLite | Database management |
| Microsoft Excel | Financial reporting |
| Power BI | Interactive dashboard development |
| Power Query | Data transformation |
| DAX | Financial KPI calculations |
| Pytest | Automated testing |
| Git & GitHub | Version control |
| VS Code | Development environment |

## 4. Dataset Overview

The project uses a synthetic banking loan dataset designed for educational and analytical purposes.

| Dataset Attribute | Details |
|---|---|
| Original Records | 50,000 |
| Cleaned Records | 49,800 |
| Unique Customers | 30,135 |
| Original Features | 24 |
| Processed Features | 39 |
| Duplicate Records Removed | 200 |
| Analysis Period | 2017–2021 |
| Currency | USD |

### Key Dataset Features

- Loan ID and customer ID
- Loan amount and interest rate
- Annual income
- Debt-to-income ratio
- Loan status and purpose
- Credit grade and sub-grade
- Employment length
- Home ownership
- Loan issue date
- Total payment
- Geographical location

## 5. Project Workflow

Raw Financial Dataset → Data Cleaning → Feature Engineering → Exploratory Data Analysis → SQL Analysis → Excel Reporting → Power BI Data Modeling → DAX Calculations → Interactive Dashboards → Business Insights → Automated Testing

## 6. Key Financial KPIs

| Financial Metric | Value |
|---|---:|
| Total Loans | 49,800 |
| Total Customers | 30,135 |
| Total Funded Amount | $752,719,650 |
| Total Amount Received | $585,541,834.70 |
| Average Loan Amount | $15,114.85 |
| Average Annual Income | $76,725.16 |
| Average Interest Rate | 11.82% |
| Average DTI | 19.16% |
| Good Loans | 43,667 |
| Bad Loans | 6,133 |
| Good Loan Percentage | 87.68% |
| Bad Loan Percentage | 12.32% |
| Payment-to-Funded Ratio | 77.79% |

## 7. Power BI Dashboards

Developed four interactive Power BI dashboard pages to monitor financial performance, customer behaviour and credit risk.

### Dashboard 1 – Executive Summary

Provides a comprehensive overview of banking loan portfolio performance.

**Key Features:**

- Financial KPI cards
- Monthly loan funding trends
- Loan status distribution
- Interactive year filtering

![Executive Summary](images/powerbi_executive_summary.png)

### Dashboard 2 – Financial Risk Analysis

Evaluates observed credit risk across different borrower and loan categories.

**Key Features:**

- Good and bad loan analysis
- Charge-off percentage
- Credit grade risk analysis
- Debt-to-income risk analysis
- Loan purpose risk analysis
- Payment-to-funded ratio

![Financial Risk Analysis](images/powerbi_financial_risk_analysis.png)

### Dashboard 3 – Customer Analysis

Analyzes customer characteristics, financial profiles and borrowing behaviour.

**Key Features:**

- Customer segmentation
- Income group analysis
- Employment length analysis
- Home ownership analysis
- Income-based loan risk
- Interactive year filtering

![Customer Analysis](images/powerbi_customer_analysis.png)

### Dashboard 4 – Detailed Loan Analysis

Provides detailed loan-level information and geographical lending analysis.

**Key Features:**

- State-wise loan funding
- Loan distribution by purpose
- Detailed loan records
- Financial performance indicators
- Interactive year filtering

![Detailed Loan Analysis](images/powerbi_detailed_loan_analysis.png)

## 8. Exploratory Data Analysis

Performed exploratory data analysis using Python and developed 12 visualizations to identify financial trends, customer characteristics and risk patterns.

### Loan Status Distribution

![Loan Status Distribution](images/01_loan_status_distribution.png)

### Good vs Bad Loan Distribution

![Good vs Bad Loans](images/02_good_vs_bad_loans.png)

### Monthly Loan Funding Trends

![Monthly Funding Trends](images/03_monthly_funded_amount.png)

### Credit Grade Risk Analysis

![Credit Grade Risk](images/06_loan_grade_risk.png)

### Debt-to-Income Risk Analysis

![DTI Risk Analysis](images/08_dti_risk_analysis.png)

### Financial Correlation Analysis

![Correlation Heatmap](images/12_correlation_heatmap.png)

## 9. SQL Analysis

Developed and successfully executed 15 SQL queries across basic, intermediate and advanced difficulty levels using SQLite.

### Basic SQL Analysis

- Financial KPI calculations
- Loan status analysis
- Yearly lending trends
- Loan purpose analysis
- State-wise financial performance

### Intermediate SQL Analysis

- Conditional aggregation using CASE WHEN
- Good and bad loan classification
- Credit grade risk analysis
- Customer income segmentation
- GROUP BY and HAVING
- Subqueries

### Advanced SQL Analysis

- Common Table Expressions (CTEs)
- Window functions
- RANK and ROW_NUMBER
- LAG function
- Month-over-month growth analysis
- Cumulative lending analysis
- Portfolio risk comparison
- Customer ranking

All 15 SQL query results were successfully exported as CSV reports.

## 10. Excel Financial Reporting

Developed a comprehensive Excel financial reporting workbook to support financial analysis and business performance monitoring.

### Key Features

- Executive financial summary
- Structured loan data
- Financial KPI calculations
- Monthly and yearly lending trends
- Credit grade risk analysis
- Customer income analysis
- Loan purpose analysis
- State-wise financial analysis
- Top customer analysis
- Financial charts and visualizations
- Interactive dashboard with year selection

## 11. Key Business Insights

### Loan Portfolio Performance

- The portfolio recorded approximately $752.72 million in total loan funding.
- Annual lending remained relatively stable between 2017 and 2021.
- The overall observed charge-off rate was 12.32%.

### Credit Grade Risk

- Grade A recorded the lowest charge-off rate of 4.53%.
- Grade G recorded the highest charge-off rate of 45.87%.
- Grade G loans had approximately ten times the observed charge-off rate of Grade A loans.
- Lower credit grades were associated with higher interest rates and higher charge-off rates.

### Customer Income Analysis

- Middle-income customers represented the largest borrowing segment.
- High-income customers received larger average loan amounts.
- Charge-off rates remained relatively similar across income categories, suggesting that income alone is insufficient for credit risk assessment.

### Loan Purpose Analysis

- Debt consolidation was the most common loan purpose, accounting for 23,981 loans.
- Small business loans recorded the highest purpose-level charge-off rate of 13.31%.
- Medical loans recorded the lowest purpose-level charge-off rate of 10.88%.

### Debt-to-Income Analysis

- High DTI borrowers recorded comparatively higher charge-off rates.
- Low DTI borrowers demonstrated lower observed charge-off rates.
- DTI is a useful variable for borrower risk segmentation.

### Geographical Analysis

- New Jersey recorded the highest funded amount of approximately $51.37 million.
- Pennsylvania recorded the highest state-level charge-off rate of 13.45%.
- Massachusetts recorded the lowest state-level charge-off rate of 11.87%.

### Business Recommendations

- Strengthen credit risk monitoring for lower-grade loans.
- Monitor borrowers with high debt-to-income ratios.
- Combine multiple borrower characteristics for credit risk assessment.
- Monitor high-risk loan categories and repayment patterns.
- Use interactive dashboards to support financial performance monitoring.

For detailed findings, refer to the [Business Insights Report](reports/business_insights.md).

## 12. Automated Testing

Implemented automated testing using Pytest to ensure data quality, financial calculation accuracy and consistency between Python and SQL.

### Testing Coverage

- Dataset availability and structure
- Duplicate record validation
- Unique loan ID validation
- Missing value validation
- Loan amount validation
- Interest rate validation
- Debt-to-income validation
- Loan status validation
- Good and bad loan classification
- Financial KPI accuracy
- Database availability
- Python and SQL consistency

### Test Results

| Testing Metric | Result |
|---|---:|
| Total Tests | 15 |
| Passed | 15 |
| Failed | 0 |
| Success Rate | 100% |
| Execution Time | 1.26 seconds |

**Final Test Result: 15 passed in 1.26s**

All automated tests passed successfully without errors.

## 13. Project Limitations

- The dataset is synthetic and intended for educational and portfolio purposes.
- The analysis does not represent an actual banking institution.
- Current and fully paid loans are grouped as good loans for reporting purposes.
- Current loans may experience future charge-offs.
- The payment-to-funded ratio does not directly represent profitability or financial loss.
- Differences in loan maturity may influence repayment comparisons.
- Observed relationships do not establish causation.
- The project focuses on descriptive and diagnostic analytics rather than predictive credit risk modeling.

## 14. Future Enhancements

- Machine learning-based loan default prediction.
- Predictive credit risk scoring.
- Automated Power BI dashboard refresh.
- Cloud-based database integration.
- Advanced financial forecasting.
- Real-time financial performance monitoring.
- Integration with additional banking datasets.

## 15. Conclusion

The Banking Loan Performance & Financial Risk Analytics project demonstrates a comprehensive end-to-end data analytics workflow by integrating Python, SQL, Microsoft Excel and Power BI.

The project successfully transforms raw financial data into meaningful insights, validated financial reports and interactive business intelligence dashboards.

Through financial KPI analysis, customer segmentation, credit risk evaluation and automated testing, this project demonstrates the practical application of data analytics and business intelligence in financial performance monitoring and decision-making.