select count(*)
from {{ source('raw_data', 'fhv_tripdata') }}
 

