SELECT 
    *,
    CAST(total_amount AS DOUBLE) as total_amount_clean
FROM bronze_nyctaxi_test
WHERE trip_distance > 0
