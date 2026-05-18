with deduped as (

    select distinct
        vendor_id,
        pickup_datetime,
        pickup_location_id,
        total_amount,
        payment_type

    from {{ ref('int_trips_unioned') }} limit 100

),

final as (

    select
        *,

        {{ dbt_utils.generate_surrogate_key([
            'vendor_id',
            'pickup_datetime',
            'pickup_location_id',
            'total_amount'
        ]) }} as trip_id

    from deduped limit 100

)

select *
from final limit 100