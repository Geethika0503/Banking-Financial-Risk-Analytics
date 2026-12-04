-- ==========================================
-- ADVANCED SQL BUSINESS ANALYSIS
-- Banking Financial Risk Analytics
-- ==========================================


-- Query 1: State-wise Funding Ranking
-- Concepts: CTE, RANK, Window Functions

WITH state_summary AS (
    SELECT
        address_state,
        COUNT(*) AS total_loans,
        SUM(loan_amount) AS funded_amount,
        SUM(default_flag) AS charged_off_loans,
        AVG(default_flag) * 100 AS charged_off_rate
    FROM financial_loans
    GROUP BY address_state
)

SELECT
    RANK() OVER (
        ORDER BY funded_amount DESC
    ) AS funding_rank,
    address_state,
    total_loans,
    ROUND(funded_amount, 2) AS funded_amount,
    charged_off_loans,
    ROUND(charged_off_rate, 2) AS charged_off_rate

FROM state_summary
ORDER BY funding_rank;


-- Query 2: Month-over-Month Funding Growth
-- Concepts: CTE, LAG, Window Functions

WITH monthly_summary AS (
    SELECT
        year_month,
        COUNT(*) AS total_loans,
        SUM(loan_amount) AS funded_amount
    FROM financial_loans
    GROUP BY year_month
),

monthly_growth AS (
    SELECT
        year_month,
        total_loans,
        funded_amount,

        LAG(funded_amount) OVER (
            ORDER BY year_month
        ) AS previous_month_funding

    FROM monthly_summary
)

SELECT
    year_month,
    total_loans,
    ROUND(funded_amount, 2) AS funded_amount,

    ROUND(previous_month_funding, 2)
        AS previous_month_funding,

    ROUND(
        100.0 * (
            funded_amount - previous_month_funding
        ) / NULLIF(previous_month_funding, 0),
        2
    ) AS mom_growth_pct

FROM monthly_growth
ORDER BY year_month;


-- Query 3: Cumulative Loan Funding
-- Concepts: CTE, SUM OVER, Running Total

WITH monthly_summary AS (
    SELECT
        year_month,
        COUNT(*) AS total_loans,
        SUM(loan_amount) AS funded_amount
    FROM financial_loans
    GROUP BY year_month
)

SELECT
    year_month,
    total_loans,

    ROUND(funded_amount, 2)
        AS monthly_funded_amount,

    SUM(total_loans) OVER (
        ORDER BY year_month
        ROWS BETWEEN UNBOUNDED PRECEDING
        AND CURRENT ROW
    ) AS cumulative_loans,

    ROUND(
        SUM(funded_amount) OVER (
            ORDER BY year_month
            ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
        ), 2
    ) AS cumulative_funded_amount

FROM monthly_summary
ORDER BY year_month;


-- Query 4: Grade Risk vs Portfolio Risk
-- Concepts: CTE, CROSS JOIN

WITH grade_summary AS (
    SELECT
        grade,
        COUNT(*) AS total_loans,
        SUM(default_flag) AS charged_off_loans,
        AVG(default_flag) * 100 AS grade_risk
    FROM financial_loans
    GROUP BY grade
),

portfolio_summary AS (
    SELECT
        AVG(default_flag) * 100 AS portfolio_risk
    FROM financial_loans
)

SELECT
    g.grade,
    g.total_loans,
    g.charged_off_loans,

    ROUND(g.grade_risk, 2)
        AS grade_charged_off_rate,

    ROUND(p.portfolio_risk, 2)
        AS portfolio_charged_off_rate,

    ROUND(
        g.grade_risk - p.portfolio_risk, 2
    ) AS risk_difference_pp,

    CASE
        WHEN g.grade_risk > p.portfolio_risk
            THEN 'Above Portfolio Risk'
        WHEN g.grade_risk < p.portfolio_risk
            THEN 'Below Portfolio Risk'
        ELSE 'Equal to Portfolio Risk'
    END AS risk_classification

FROM grade_summary g
CROSS JOIN portfolio_summary p
ORDER BY g.grade;


-- Query 5: Top 10 Customers by Total Loan Funding
-- Concepts: CTE, ROW_NUMBER, Aggregates

WITH customer_summary AS (
    SELECT
        member_id,
        COUNT(*) AS total_loans,
        SUM(loan_amount) AS total_funded,
        SUM(total_payment) AS total_received,
        SUM(default_flag) AS charged_off_loans
    FROM financial_loans
    GROUP BY member_id
),

ranked_customers AS (
    SELECT
        *,
        ROW_NUMBER() OVER (
            ORDER BY total_funded DESC, member_id
        ) AS customer_rank
    FROM customer_summary
)

SELECT
    customer_rank,
    member_id,
    total_loans,

    ROUND(total_funded, 2)
        AS total_funded,

    ROUND(total_received, 2)
        AS total_received,

    charged_off_loans,

    ROUND(
        100.0 * total_received
        / NULLIF(total_funded, 0), 2
    ) AS payment_to_funded_pct

FROM ranked_customers
WHERE customer_rank <= 10
ORDER BY customer_rank;