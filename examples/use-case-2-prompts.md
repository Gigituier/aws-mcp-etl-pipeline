# Use Case 2: Migration to S3 Tables

This document contains the exact prompts used in Use Case 2 for migrating data from Redshift to S3 Tables using conversational AI.

## Scenario
Data engineers use conversational AI to build ETL pipelines from Redshift to S3 Tables, generating parameterized scripts suitable for production use.

## Step-by-Step Prompts

### 1. Create S3 Tables
```
Create a new S3 table bucket called order-customer-data-blog with namespace ns_order_customer_data_blog
```

**Expected Result**: Creates S3 Tables bucket and namespace for storing Apache Iceberg tables.

### 2. Import Data to S3 Tables
```
Import all files beginning with 'order_customer_data' into namespace 'ns_order_customer_data_blog' from S3 bucket 'conversationalai-blog-1-<your AWS account number>'
```

**Expected Result**: 
- Imports CSV files from S3 bucket into S3 Tables
- Creates Apache Iceberg table structure
- Handles schema inference automatically

### 3. Verify Import Completion
```
check if import completed
```

**Expected Result**: Shows import status and any errors or warnings.

### 4. Sample Imported Data
```
sample a few records
```

**Expected Result**: Displays sample records from the imported S3 Tables to verify data integrity.

### 5. Generate Production Script
```
Create a PySpark script that takes order date as a parameter and imports 'order_customer_data*' files from S3 bucket 'conversationalai-blog-1-<your AWS account number>' into namespace 'ns_order_customer_data_blog', and save the script to the bucket's script folder.
```

**Expected Result**: 
- Generates parameterized PySpark script
- Includes proper Iceberg configuration
- Handles command-line arguments
- Saves script to specified S3 location

## Generated PySpark Script Structure

The AI generates a script with these key components:

```python
import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# Parameter validation
if len(sys.argv) != 2:
    print("Usage: script.py <order_date>")
    sys.exit(1)

order_date = sys.argv[1]

# Spark session with Iceberg support
spark = SparkSession.builder \
    .appName("ImportOrderCustomerDataFiltered") \
    .config("spark.sql.extensions", "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions") \
    .config("spark.sql.catalog.spark_catalog", "org.apache.iceberg.spark.SparkSessionCatalog") \
    .config("spark.sql.catalog.spark_catalog.type", "hive") \
    .getOrCreate()

# Data processing logic
df = spark.read \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .csv("s3://bucket/order_customer_data*")

filtered_df = df.filter(col("o_orderdate") == order_date)

filtered_df.write \
    .format("iceberg") \
    .mode("overwrite") \
    .saveAsTable("ns_order_customer_data_blog.order_customer_data")
```

## Advanced Prompts for Production

### Create Incremental Load Script
```
Create a PySpark script for incremental loading that processes only new or updated records based on a watermark timestamp, with error handling and logging
```

### Add Data Validation
```
Enhance the PySpark script to include data quality checks, schema validation, and generate data lineage information
```

### Create Monitoring Dashboard
```
Generate CloudWatch metrics and alarms for monitoring the ETL pipeline performance and data quality
```

### Implement Error Handling
```
Add comprehensive error handling, retry logic, and dead letter queue for failed records in the PySpark script
```

## S3 Tables Benefits

### Performance Advantages
- **Query Performance**: Optimized for analytical queries
- **Compression**: Automatic compression and optimization
- **Partitioning**: Intelligent data partitioning
- **Caching**: Built-in query result caching

### Management Features
- **Schema Evolution**: Handle schema changes gracefully
- **Time Travel**: Query historical data versions
- **ACID Transactions**: Ensure data consistency
- **Automatic Compaction**: Optimize file sizes

### Integration Benefits
- **Multi-Engine**: Works with Spark, Athena, EMR
- **Serverless**: No infrastructure management
- **Cost-Effective**: Pay only for storage and queries
- **Scalable**: Handles petabyte-scale datasets

## Production Considerations

### 1. Performance Optimization
```python
# Optimize Spark configuration
spark.conf.set("spark.sql.adaptive.enabled", "true")
spark.conf.set("spark.sql.adaptive.coalescePartitions.enabled", "true")
spark.conf.set("spark.serializer", "org.apache.spark.serializer.KryoSerializer")
```

### 2. Error Handling
```python
try:
    # ETL logic here
    pass
except Exception as e:
    # Log error and send to dead letter queue
    logger.error(f"ETL failed: {str(e)}")
    send_to_dlq(failed_records)
    raise
```

### 3. Monitoring and Alerting
```python
# CloudWatch metrics
cloudwatch = boto3.client('cloudwatch')
cloudwatch.put_metric_data(
    Namespace='ETL/Pipeline',
    MetricData=[{
        'MetricName': 'RecordsProcessed',
        'Value': record_count,
        'Unit': 'Count'
    }]
)
```

### 4. Data Quality Validation
```python
# Validate data quality
quality_checks = [
    df.count() > 0,  # Non-empty dataset
    df.filter(col("o_orderkey").isNull()).count() == 0,  # No null keys
    df.select("o_orderdate").distinct().count() == 1  # Single date
]

if not all(quality_checks):
    raise ValueError("Data quality validation failed")
```

## Testing Strategy

### Unit Tests
- Test individual functions
- Mock external dependencies
- Validate data transformations

### Integration Tests
- Test end-to-end pipeline
- Validate S3 Tables integration
- Check data consistency

### Performance Tests
- Benchmark with production data volumes
- Test with different cluster sizes
- Validate query performance

## Deployment Pipeline

### 1. Development
- Local testing with sample data
- Unit test execution
- Code quality checks

### 2. Staging
- Integration testing
- Performance validation
- Security scanning

### 3. Production
- Blue-green deployment
- Monitoring setup
- Rollback procedures

## Common Issues and Solutions

### Issue: Schema Mismatch
**Solution**: Implement schema validation and evolution handling

### Issue: Large File Processing
**Solution**: Use dynamic partitioning and optimize Spark configuration

### Issue: Memory Errors
**Solution**: Increase executor memory and optimize data processing logic

### Issue: Slow Queries
**Solution**: Implement proper partitioning and use columnar formats
