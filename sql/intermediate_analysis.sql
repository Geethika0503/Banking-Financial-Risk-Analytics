-- ==========================================
-- INTERMEDIATE SQL BUSINESS ANALYSIS
-- Banking Financial Risk Analytics
-- ==========================================


-- Query 1: Good Loan vs Bad Loan Performance
-- Concepts: CASE WHEN, SUM, Aggregate Functions

SELECT
    COUNT(*) AS total_loans,

    SUM(
        CASE
            WHEN loan_category = 'Good Loan'
            THEN 1 ELSE 0
        END
    ) AS good_loans,

    SUM(
        CASE
            WHEN loan_category = 'Bad Loan'
            THEN 1 ELSE 0
        END
    ) AS bad_loans,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN loan_category = 'Good Loan'
                THEN 1 ELSE 0
            END
        ) / COUNT(*), 2
    ) AS good_loan_pct,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN loan_category = 'Bad Loan'
                THEN 1 ELSE 0
            END
        ) / COUNT(*), 2
    ) AS bad_loan_pct

FROM financial_loans;


-- Query 2: Loan Grade Risk Analysis
-- Concepts: GROUP BY, CASE WHEN, Aggregates

SELECT
    grade,
    COUNT(*) AS total_loans,

    SUM(
        CASE
            WHEN loan_status = 'Charged Off'
            THEN 1 ELSE 0
        END
    ) AS charged_off_loans,

    ROUND(AVG(default_flag) * 100, 2)
        AS charged_off_rate,

    ROUND(AVG(int_rate) * 100, 2)
        AS avg_interest_rate,

    ROUND(SUM(loan_amount), 2)
        AS funded_amount

FROM financial_loans
GROUP BY grade
ORDER BY grade;


-- Query 3: Income Category Risk Analysis
-- Concepts: GROUP BY, CASE WHEN, ORDER BY

SELECT
    income_category,
    COUNT(*) AS total_loans,

    ROUND(AVG(annual_income), 2)
        AS avg_annual_income,

    ROUND(AVG(loan_amount), 2)
        AS avg_loan_amount,

    ROUND(AVG(dti) * 100, 2)
        AS avg_dti,

    SUM(default_flag)
        AS charged_off_loans,

    ROUND(AVG(default_flag) * 100, 2)
        AS charged_off_rate

FROM financial_loans
GROUP BY income_category

ORDER BY CASE income_category
    WHEN 'Low Income' THEN 1
    WHEN 'Middle Income' THEN 2
    WHEN 'Upper Middle Income' THEN 3
    WHEN 'High Income' THEN 4
END;


-- Query 4: High-Risk Loan Purposes
-- Concepts: GROUP BY, HAVING

SELECT
    purpose,
    COUNT(*) AS total_loans,

    SUM(default_flag)
        AS charged_off_loans,

    ROUND(AVG(default_flag) * 100, 2)
        AS charged_off_rate,

    ROUND(SUM(loan_amount), 2)
        AS funded_amount

FROM financial_loans

GROUP BY purpose

HAVING COUNT(*) >= 100
    AND AVG(default_flag) > 0.10

ORDER BY charged_off_rate DESC;


-- Query 5: Loans Above Average Loan Amount
-- Concepts: Subqueries, WHERE, Aggregates

SELECT
    grade,
    COUNT(*) AS above_average_loans,

    ROUND(AVG(loan_amount), 2)
        AS avg_loan_amount,

    ROUND(SUM(loan_amount), 2)
        AS total_funded,

    ROUND(AVG(default_flag) * 100, 2)
        AS charged_off_rate

FROM financial_loans

WHERE loan_amount > (
    SELECT AVG(loan_amount)
    FROM financial_loans
)

GROUP BY grade
ORDER BY total_funded DESC;