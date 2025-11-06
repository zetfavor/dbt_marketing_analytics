-- models/marts/mart_marketing_kpis.sql
-- Purpose: The final, aggregated table for marketing KPIs (Cost, Users, CAC).
-- Grain: One row per month, per channel, per source.

with monthly_spend as (
    -- 1. Aggregate spend to the new grain
    select
        spend_month,
        acquisition_channel,
        acquisition_source,
        sum(cost_usd) as total_cost
    from {{ ref('stg_spend') }}
    group by 1, 2, 3
),

monthly_acquisitions as (
    -- 2. Aggregate new users to the new grain
    select
        s.cohort_month,
        a.acquisition_channel,
        a.acquisition_source,
        count(s.user_guid) as total_new_users
    from {{ ref('stg_users') }} as s
    left join {{ ref('stg_acquisition') }} as a
        on s.user_guid = a.user_guid
    group by 1, 2, 3
),

-- 3. Join spend and acquisitions.
-- We MUST use a FULL OUTER JOIN because a channel might
-- have spend but zero users, or (rarely) users but zero spend.
final as (
    select
        -- Use COALESCE to get the month from whichever table has it
        coalesce(
            s.spend_month, cast(a.cohort_month as date)
        ) as kpi_month,
        
        coalesce(
            s.acquisition_channel, a.acquisition_channel
        ) as acquisition_channel,
        
        coalesce(
            s.acquisition_source, a.acquisition_source
        ) as acquisition_source,

        -- If data is missing, treat it as 0
        coalesce(s.total_cost, 0) as total_cost,
        coalesce(a.total_new_users, 0) as total_new_users

    from monthly_spend as s
    full outer join monthly_acquisitions as a
        on s.spend_month = cast(a.cohort_month as date)
        and s.acquisition_channel = a.acquisition_channel
        and s.acquisition_source = a.acquisition_source
),

-- 4. Calculate the final CAC
-- We do this in a separate step to keep the logic clean
-- and use dbt_utils.safe_divide for "pro-level" safety.
final_with_cac as (
    select
        *,
        
        -- This is a "senior" best practice.
        -- It's a macro from the dbt_utils package that
        -- automatically handles "divide by zero" errors.
        {{ dbt_utils.safe_divide('total_cost', 'total_new_users') }} as cac

    from final
)

select * from final_with_cac