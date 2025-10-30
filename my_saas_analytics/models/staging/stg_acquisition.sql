-- models/staging/stg_acquisition.sql
-- Purpose: Stage and clean user acquisition data for downstream analytics.

with source_data as (
    -- Read raw acquisition data from the source defined in `stg_schema.yml`
    select *
    from {{ source('raw_data_portfolio', 'acquisition') }}
),

final as (
    select
        -- Standardized user ID for joins with other staging tables
        user_id as user_guid,

        -- Clean acquisition channel and source, handling potential nulls
        lower(coalesce(channel, 'unknown')) as acquisition_channel,
        lower(coalesce(source, 'unknown')) as acquisition_source

    from source_data

    -- Senior-level pattern: 
    -- Currently, we only include users with acquisition data.
    -- In a production setup, we'd LEFT JOIN to the `stg_users` table
    -- to ensure every user has a row, even if acquisition info is missing.
)

select *
from final
