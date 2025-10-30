-- models/staging/stg_users.sql
-- Purpose: Stage and clean user data for downstream transformations.

with source_data as (
    -- The source() function reads from sources defined in `stg_schema.yml`
    select *
    from {{ source('raw_data_portfolio', 'users') }}
),

final as (
    select
        -- Explicit and consistent naming to avoid ambiguity later
        user_id as user_guid,

        -- Cast signup_date to proper timestamp for BigQuery
        cast(signup_date as timestamp) as signed_up_at_ts,

        -- Derive cohort month (used for retention, LTV, etc.)
        date_trunc(cast(signup_date as timestamp), month) as cohort_month
    from source_data
)

select *
from final
