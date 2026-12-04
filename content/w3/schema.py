"""The TLC green taxi data dictionary: 20 column names and the type of each.

validate() checks the column names. Compare the types by eye with df.dtypes.
"""

# column name -> type
SCHEMA = {
    "VendorID": "numeric",
    "lpep_pickup_datetime": "datetime",
    "lpep_dropoff_datetime": "datetime",
    "store_and_fwd_flag": "text",
    "RatecodeID": "numeric",
    "PULocationID": "numeric",
    "DOLocationID": "numeric",
    "passenger_count": "numeric",
    "trip_distance": "numeric",
    "fare_amount": "numeric",
    "extra": "numeric",
    "mta_tax": "numeric",
    "tip_amount": "numeric",
    "tolls_amount": "numeric",
    "improvement_surcharge": "numeric",
    "total_amount": "numeric",
    "payment_type": "numeric",
    "trip_type": "numeric",
    "congestion_surcharge": "numeric",
    "cbd_congestion_fee": "numeric",
}
