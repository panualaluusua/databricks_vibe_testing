# Databricks notebook source
from pyspark import pipelines as dp
from pyspark.sql import functions as F

# -------------------------------------------------------------------------
# This pipeline was generated using the 'spark-declarative-pipelines' skill
# Pattern: Medallion Architecture (Bronze -> Silver -> Gold)
# -------------------------------------------------------------------------

# Bronze: Ingest raw data using Auto Loader
@dp.table(name="bronze_nyctaxi", comment="Raw ingestion of NYC Taxi data")
def bronze_nyctaxi():
    return (
        spark.readStream.format("cloudFiles")
        .option("cloudFiles.format", "json")
        .load("/databricks-datasets/nyctaxi/sample/json") # Sample data source
        .withColumn("_ingested_at", F.current_timestamp())
    )

# Silver: Clean and filter data
@dp.table(name="silver_nyctaxi", comment="Cleaned taxi data")
def silver_nyctaxi():
    return (
        spark.readStream.table("bronze_nyctaxi")
        .filter(F.col("trip_distance") > 0)
        .withColumn("total_amount", F.col("total_amount").cast("double"))
    )

# Gold: Aggregated business metrics
@dp.materialized_view(name="gold_daily_revenue", comment="Daily revenue aggregation")
def gold_daily_revenue():
    return (
        spark.read.table("silver_nyctaxi")
        .groupBy(F.to_date("tpep_pickup_datetime").alias("pickup_date"))
        .agg(
            F.sum("total_amount").alias("daily_revenue"),
            F.count("*").alias("total_trips")
        )
    )
