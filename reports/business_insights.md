# Banking Financial Risk Analytics – Business Insights

## 1. Executive Summary

This project analyzes 49,800 synthetic loan records belonging to 30,135 unique customers between 2017 and 2021. The objective is to evaluate lending performance, customer behaviour, financial risk and repayment patterns using Python, SQL, Excel and Power BI.

## 2. Key Performance Indicators

| Metric | Value |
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

## 3. Key Business Findings

### Loan Portfolio Performance

- The portfolio recorded approximately $752.72 million in loan funding.
- Annual lending remained relatively stable between 2017 and 2021.
- The overall observed charge-off rate was 12.32%.

### Credit Grade Risk

- Grade A recorded the lowest charge-off rate at 4.53%.
- Grade G recorded the highest charge-off rate at 45.87%.
- Grade G loans had approximately ten times the observed charge-off rate of Grade A loans.
- Lower credit grades were associated with higher interest rates and higher financial risk.

### Debt-to-Income Risk

- High DTI customers recorded the highest charge-off percentage.
- Low DTI customers demonstrated comparatively better repayment outcomes.
- DTI is a useful variable for borrower risk segmentation.

### Customer Income Analysis

- Middle-income customers accounted for the largest number of loans.
- High-income customers received larger average loan amounts.
- Charge-off rates were relatively similar across income categories, suggesting that income alone is insufficient for assessing credit risk.

### Loan Purpose Analysis

- Debt consolidation was the most common loan purpose, accounting for 23,981 loans.
- Small business loans recorded the highest purpose-level charge-off rate at 13.31%.
- Medical loans recorded the lowest purpose-level charge-off rate at 10.88%.

### Geographical Analysis

- New Jersey recorded the highest funded amount at approximately $51.37 million.
- Pennsylvania recorded the highest state-level charge-off rate at 13.45%.
- Massachusetts recorded the lowest state-level charge-off rate at 11.87%.

## 4. Business Recommendations

- Strengthen credit risk assessment for lower-grade loans.
- Monitor borrowers with high debt-to-income ratios.
- Combine income, credit grade and DTI when evaluating borrower risk.
- Monitor small business lending and debt consolidation portfolios.
- Use interactive dashboards to track lending performance and emerging risk patterns.
- Compare repayment performance across loan origination cohorts while accounting for loan maturity.

## 5. Project Limitations

- The dataset is synthetic and does not represent an actual financial institution.
- Current and fully paid loans are grouped as good loans for reporting purposes.
- Current loans may still experience future charge-offs.
- The payment-to-funded ratio does not directly represent profitability or financial loss.
- Observed relationships do not establish causation.

## 6. Conclusion

The analysis demonstrates how data analytics and business intelligence tools can support financial performance monitoring, customer segmentation and credit risk assessment. The interactive Power BI dashboard enables users to explore key financial indicators and identify patterns across multiple lending categories.