# Use Case 1: Data Extraction to S3

This document contains the exact prompts used in Use Case 1 for extracting data from Redshift to S3 using conversational AI.

## Scenario
A data scientist urgently needs order data from Redshift for a high-priority project. Instead of writing traditional code, they use AI tools to extract and transfer the data to an S3 bucket.

## Step-by-Step Prompts

### 1. Create S3 Bucket
```
create new s3 standard bucket with name conversationalai-blog-1-<your AWS account number>
```

**Expected Result**: Creates a new S3 bucket for storing extracted data.

### 2. List Redshift Tables
```
list all tables in public schema and count the number of records in each table
```

**Expected Result**: Shows all available tables in the Redshift public schema with record counts.

### 3. Sample Table Data
```
list 10 records from orders table
```

**Expected Result**: Displays sample records from the orders table to understand data structure.

### 4. Extract Filtered Data
```
Using the Redshift UNLOAD command, extract and export order details and customer information data where order priority is '1-URGENT', '2-HIGH', or '3-MEDIUM' into CSV file format, then store the output in the S3 bucket 'conversationalai-blog-1-<your AWS account number>', ensuring all relevant order and customer data fields are included in the export.
```

**Expected Result**: 
- Joins Customer and Order tables on custkey column
- Filters for high-priority orders only
- Exports data as CSV to specified S3 bucket
- Includes all relevant fields from both tables

### 5. Verify Data Export
```
list a few records data files in conversationalai-blog-1-<your AWS account number> bucket
```

**Expected Result**: Shows the exported CSV files in the S3 bucket and displays sample content.

### 6. Data Quality Check
```
do a quality check on the data in the bucket conversationalai-blog-1-<your AWS account number> and save the report to another s3 bucket: conversationalai-blog-<your AWS account number>
```

**Expected Result**: 
- Performs comprehensive data validation
- Checks for null values, duplicates, data types
- Generates quality report with recommendations
- Saves report to specified S3 bucket

## Generated SQL Example

The AI typically generates SQL similar to this:

```sql
UNLOAD (
    'SELECT 
        o.o_orderkey,
        o.o_custkey,
        o.o_orderstatus,
        o.o_totalprice,
        o.o_orderdate,
        o.o_orderpriority,
        c.c_custkey,
        c.c_name,
        c.c_address,
        c.c_phone
    FROM orders o
    JOIN customer c ON o.o_custkey = c.c_custkey
    WHERE o.o_orderpriority IN (''1-URGENT'', ''2-HIGH'', ''3-MEDIUM'')'
)
TO 's3://conversationalai-blog-1-<account-id>/order_customer_data'
IAM_ROLE 'arn:aws:iam::<account-id>:role/RedshiftRole'
CSV
HEADER
GZIP;
```

## Quality Check Results

The quality check typically includes:

### Data Validation Report
- **Total Records**: Number of exported records
- **Column Count**: Number of fields in the dataset
- **Data Types**: Validation of expected data types
- **Null Values**: Percentage of null values per column
- **Duplicates**: Count of duplicate records
- **File Size**: Size of exported files

### Recommendations for Production
- Implement data validation rules
- Set up monitoring for data quality metrics
- Consider partitioning for large datasets
- Add error handling and retry logic
- Implement data lineage tracking

## Tips for Success

1. **Be Specific**: Include exact bucket names and filter criteria
2. **Verify Results**: Always check the exported data before proceeding
3. **Quality First**: Run quality checks on all extracted data
4. **Security**: Ensure proper IAM roles and bucket policies
5. **Documentation**: Keep track of extraction parameters for reproducibility

## Common Issues and Solutions

### Issue: Permission Denied
**Solution**: Ensure Redshift has proper IAM role for S3 access

### Issue: Large Dataset Export
**Solution**: Use partitioning in UNLOAD command or split by date ranges

### Issue: Data Type Mismatches
**Solution**: Explicitly cast columns in the SELECT statement

### Issue: Empty Results
**Solution**: Verify filter criteria and table relationships
