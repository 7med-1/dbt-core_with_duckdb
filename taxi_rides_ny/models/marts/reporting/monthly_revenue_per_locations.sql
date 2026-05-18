with trips as (

    select *
    from {{ ref('int_trips_unioned') }}

),

monthly_revenue as (

    select
        date_trunc('month', pickup_datetime) as month,
        pickup_location_id as zone_id,
        sum(total_amount) as revenue,
        count(*) as trips

    from trips

    group by 1, 2

)

-- select *
-- from monthly_revenue
-- order by month, revenue desc

select count(*) from monthly_revenue 