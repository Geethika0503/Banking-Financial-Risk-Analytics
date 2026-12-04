-- ==========================================
-- BASIC SQL BUSINESS ANALYSIS
-- Banking Financial Risk Analytics
-- ==========================================


-- Query 1: Overall Financial KPIs

SELECT
    COUNT(*) AS total_loans,
    COUNT(DISTINCT member_id) AS total_customers,
    ROUND(SUM(loan_amount), 2) AS total_funded,
    ROUND(SUM(total_payment), 2) AS total_received,
    ROUND(AVG(loan_amount), 2) AS avg_loan_amount,
    ROUND(AVG(int_rate) * 100, 2) AS avg_interest_rate,
    ROUND(AVG(dti) * 100, 2) AS avg_dti
FROM financial_loans;


-- Query 2: Loan Status Analysis

SELECT
    loan_status,
    COUNT(*) AS total_loans,
    ROUND(SUM(loan_amount), 2) AS funded_amount,
    ROUND(SUM(total_payment), 2) AS received_amount,
    ROUND(AVG(int_rate) * 100, 2) AS avg_interest_rate
FROM financial_loans
GROUP BY loan_status
ORDER BY total_loans DESC;


-- Query 3: Yearly Loan Performance

SELECT
    issue_year,
    COUNT(*) AS total_loans,
    ROUND(SUM(loan_amount), 2) AS funded_amount,
    ROUND(SUM(total_payment), 2) AS received_amount,
    ROUND(AVG(int_rate) * 100, 2) AS avg_interest_rate
FROM financial_loans
GROUP BY issue_year
ORDER BY issue_year;


-- Query 4: Loan Purpose Analysis

SELECT
    purpose,
    COUNT(*) AS total_loans,
    ROUND(SUM(loan_amount), 2) AS funded_amount,
    ROUND(AVG(loan_amount), 2) AS avg_loan_amount
FROM financial_loans
GROUP BY purpose
ORDER BY funded_amount DESC;


-- Query 5: Top 10 States by Funded Amount

SELECT
    address_state,
    COUNT(*) AS total_loans,
    ROUND(SUM(loan_amount), 2) AS funded_amount,
    ROUND(SUM(total_payment), 2) AS received_amount
FROM financial_loans
GROUP BY address_state
ORDER BY funded_amount DESC
LIMIT 10;