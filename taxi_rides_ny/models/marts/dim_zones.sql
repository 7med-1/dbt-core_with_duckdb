with source as (

    select *
    from {{ ref('taxi_zone_lookup') }}

),

renamed as (

    select
        LocationID as zone_id,
        borough,
        zone,
        service_zone

    from source

)

select *
from renamed