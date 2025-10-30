-- models/staging/stg_transactions.sql
-- Purpose: Stage and clean transaction data for downstream modeling and analytics.

with source_data as (
    -- The source() function reads from the source defined in `stg_schema.yml`
    select *
    from {{ source('raw_data_portfolio', 'transactions') }}
),

final as (
    select
        -- Rename and standardize IDs
        transaction_id as transaction_guid,
        user_id as user_guid,

        -- Cast and rename transaction timestamp
        cast(transaction_date as timestamp) as transaction_at_ts,

        -- Normalize naming for plan information
        plan as plan_name,

        -- Cast revenue to a safe numeric type for aggregation
        cast(revenue as numeric) as revenue_usd,

        -- Derive transaction month for cohort and trend analysis
        date_trunc(cast(transaction_date as timestamp), month) as transaction_month
    from source_data
)

select *
from final
