-- models/intermediate/int_cohorts.sql
-- Purpose: Create a "user-month" spine to track retention & revenue
-- This is the "engine" for our cohort analysis.

with users as (
    -- We ONLY read from our clean staging models using ref()
    select *
    from {{ ref('stg_users') }}
),

transactions as (
    select *
    from {{ ref('stg_transactions') }}
),

-- 1. Get all transactions aggregated by user and month
user_monthly_revenue as (
    select 
        user_guid,
        transaction_month,
        sum(revenue_usd) as total_revenue_usd
    from transactions
    group by 1, 2
),

-- 2. Create the "user-month" spine.
-- We join users to transactions to get every user's cohort
-- and every month they *ever* paid something.
cohorts as (
    select 
        u.user_guid,
        cast(u.cohort_month as date) as cohort_month,
        -- This is the "month_number" (or "cohort age") logic
        -- It calculates the number of months between the signup month
        -- and the transaction month. This is a critical piece of logic.
        -- We use DATE_DIFF from BigQuery.
        date_diff(
        cast(t.transaction_month as date), 
        cast(u.cohort_month as date), 
        month
    ) as month_number,
    t.total_revenue_usd
    from users as u
    left join user_monthly_revenue as t
        on u.user_guid = t.user_guid
)

select *
from cohorts
