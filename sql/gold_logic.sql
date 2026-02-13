SELECT 
    CAST(tpep_pickup_datetime AS DATE) as pickup_date,
    SUM(total_amount_clean) as daily_revenue, 
    COUNT(*) as total_trips
FROM silver_nyctaxi_test
GROUP BY CAST(tpep_pickup_datetime AS DATE)
