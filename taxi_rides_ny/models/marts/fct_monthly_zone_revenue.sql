with zone_revenue as (

    select
        pickup_location_id as zone_id,
        sum(total_amount) as revenue,
        count(*) as trip_count

    from {{ ref('int_trips_unioned') }}
    where service_type = 'green'
      and pickup_datetime >= '2019-10-01'
      and pickup_datetime < '2019-11-01'
      and pickup_location_id is not null
      and total_amount is not null

    group by 1
)

select *
from zone_revenue
order by trip_count desc
limit 1;