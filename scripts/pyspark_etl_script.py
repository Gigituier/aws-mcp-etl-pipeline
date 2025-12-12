#!/usr/bin/env python3
"""
Parameterized PySpark ETL Script for Order Customer Data Migration
Generated using AWS MCP and Amazon Q conversational AI

This script imports order customer data from S3 to S3 Tables with date filtering.
"""

import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

def main():
    # Validate command line arguments
    if len(sys.argv) != 4:
        print("Usage: script.py <order_date> <s3_bucket> <s3_tables_namespace>")
        print("Example: script.py 1995-01-01 conversationalai-demo-123456789 ns_order_customer_data")
        sys.exit(1)

    order_date = sys.argv[1]
    s3_bucket = sys.argv[2]
    namespace = sys.argv[3]

    # Initialize Spark with S3 Tables support
    spark = SparkSession.builder \
        .appName("ImportOrderCustomerDataFiltered") \
        .config("spark.sql.extensions", "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions") \
        .config("spark.sql.catalog.spark_catalog", "org.apache.iceberg.spark.SparkSessionCatalog") \
        .config("spark.sql.catalog.spark_catalog.type", "hive") \
        .getOrCreate()

    try:
        # Read CSV files from S3
        print(f"Reading data from s3://{s3_bucket}/order_customer_data*")
        df = spark.read \
            .option("header", "true") \
            .option("inferSchema", "true") \
            .csv(f"s3://{s3_bucket}/order_customer_data*")

        # Filter by order date
        print(f"Filtering data for order date: {order_date}")
        filtered_df = df.filter(col("o_orderdate") == order_date)
        
        record_count = filtered_df.count()
        print(f"Found {record_count} records for order date: {order_date}")

        if record_count > 0:
            # Write to S3 Tables namespace
            print(f"Writing data to S3 Tables namespace: {namespace}")
            filtered_df.write \
                .format("iceberg") \
                .mode("overwrite") \
                .saveAsTable(f"{namespace}.order_customer_data")
            
            print(f"Successfully imported {record_count} records")
        else:
            print("No records found for the specified date")

    except Exception as e:
        print(f"Error processing data: {str(e)}")
        sys.exit(1)
    
    finally:
        spark.stop()

if __name__ == "__main__":
    main()
