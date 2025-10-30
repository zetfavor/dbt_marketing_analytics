-- models/marts/mart_cohort_retention.sql
-- Purpose: The final, aggregated table for our Power BI retention chart.

with cohorts as (
    -- Read from our intermediate model
    select *
    from {{ ref('int_cohorts') }}
),

-- 1. Get the cohort size: How many users signed up in each cohort_month?
-- We must count users who had a transaction in their *first month* (month_number = 0)
-- This is a key business definition: a "retained" user is one who converted.
cohort_size as (
    select 
        cohort_month,
        count(distinct user_guid) as cohort_size
    from cohorts
    where month_number = 0
    group by 1
),

-- 2. Get the monthly active users for each cohort
cohort_activity as (
    select 
        cohort_month,
        month_number,
        -- Count unique users who were active in this "age" month
        count(distinct user_guid) as active_users,
        -- Sum up revenue for LTV calculation
        sum(total_revenue_usd) as total_revenue
    from cohorts
    where total_revenue_usd > 0  -- Only count paying, active users
    group by 1, 2
),

-- 3. Join them together to build the final matrix
final as (
    select 
        s.cohort_month,
        a.month_number,
        s.cohort_size,
        -- active_users / cohort_size = retention
        a.active_users,
        a.active_users / s.cohort_size as retention_rate,
        -- Cumulative revenue for LTV
        sum(a.total_revenue) over (
            partition by s.cohort_month
            order by a.month_number
            rows between unbounded preceding and current row
        ) as cumulative_revenue,
        -- LTV = Cumulative Revenue / Cohort Size
        (
            sum(a.total_revenue) over (
                partition by s.cohort_month
                order by a.month_number
                rows between unbounded preceding and current row
            )
        ) / s.cohort_size as cumulative_ltv
    from cohort_size as s
    left join cohort_activity as a
        on s.cohort_month = a.cohort_month
)

select *
from final
