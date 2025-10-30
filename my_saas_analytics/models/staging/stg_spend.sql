-- models/staging/stg_spend.sql
-- Purpose: Stage and clean marketing spend data for downstream analytics.

with source_data as (
    -- Read raw spend data from the source defined in `stg_schema.yml`
    select *
    from {{ source('raw_data_portfolio', 'spend') }}
),

final as (
    select
        -- Cast spend_date to proper date type
        cast(spend_date as date) as spend_date,

        -- Keep acquisition channel and source consistent with other tables
        lower(channel) as acquisition_channel,
        lower(source) as acquisition_source,

        -- Cast cost to numeric for safe aggregation
        cast(cost as numeric) as cost_usd,

        -- Derive spend month for cohort and monthly analysis
        date_trunc(cast(spend_date as date), month) as spend_month

    from source_data
)

select *
from final
