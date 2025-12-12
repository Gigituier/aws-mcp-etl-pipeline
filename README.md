# AWS MCP ETL Pipeline Project

Build intelligent ETL pipelines using AWS Model Context Protocol and Amazon Q for conversational data processing.

## Overview

This project demonstrates how to use conversational AI to automate complex ETL pipeline development, reducing engineering effort from days to hours while maintaining security best practices.

## Architecture

The solution uses AWS Model Context Protocol (MCP) servers to enable seamless integration between Large Language Models and AWS services through natural language interactions.

### Key Components
- **AWS MCP Servers**: Redshift, S3 Tables, and Data Processing
- **Amazon Q Developer** with VS Code integration
- **AWS Services**: Amazon Redshift, S3, S3 Tables, Glue, EMR, MWAA

## Use Cases

### 1. Data Extraction to S3
Data scientists can extract urgent datasets from Redshift using conversational prompts:
- Create S3 buckets via natural language
- Query and sample Redshift tables
- Join tables with complex filters
- Export data using UNLOAD commands
- Automated data quality validation

### 2. Migration to S3 Tables
Data engineers build production ETL pipelines from Redshift to S3 Tables:
- Create S3 Tables with namespaces
- Import data from S3 buckets
- Validate data loading success
- Generate parameterized PySpark scripts

## Prerequisites

- AWS Account with appropriate IAM permissions
- AWS CLI v2.27+ configured
- Visual Studio Code (1.85.0+)
- Amazon Q Developer extension

## Installation

### 1. Install MCP Servers

Install the following MCP servers in VS Code:

- [Redshift MCP Server](https://github.com/aws-samples/mcp-server-redshift)
- [S3 Tables MCP Server](https://github.com/aws-samples/mcp-server-s3-tables)
- [Data Processing MCP Server](https://github.com/aws-samples/mcp-server-data-processing) (with `--allow-write` argument)

### 2. AWS Setup

```bash
# Configure AWS CLI
aws configure

# Create Redshift Serverless workgroup (optional)
aws redshift-serverless create-workgroup \
  --workgroup-name demo-workgroup \
  --base-capacity 8
```

## Usage Examples

### Use Case 1: Quick Data Extraction

```
# Create S3 bucket
create new s3 standard bucket with name conversationalai-demo-<account-id>

# List Redshift tables
list all tables in public schema and count the number of records in each table

# Sample data
list 10 records from orders table

# Extract filtered data
Using the Redshift UNLOAD command, extract order details where priority is '1-URGENT', '2-HIGH', or '3-MEDIUM' into CSV format in S3 bucket 'conversationalai-demo-<account-id>'

# Quality check
do a quality check on the data in bucket conversationalai-demo-<account-id>
```

### Use Case 2: S3 Tables Migration

```
# Create S3 Tables
Create a new S3 table bucket called order-customer-data with namespace ns_order_customer_data

# Import data
Import all files beginning with 'order_customer_data' into namespace 'ns_order_customer_data' from S3 bucket 'conversationalai-demo-<account-id>'

# Validate import
check if import completed

# Generate production script
Create a PySpark script that takes order date as parameter and imports data from S3 to S3 Tables
```

## Generated Scripts

The project includes example scripts generated through conversational AI:

- [`pyspark_etl_script.py`](./scripts/pyspark_etl_script.py) - Parameterized PySpark script for production ETL
- [`data_quality_check.py`](./scripts/data_quality_check.py) - Automated data validation
- [`setup_infrastructure.sh`](./scripts/setup_infrastructure.sh) - Infrastructure setup script

## Best Practices

### 1. Prompt Engineering
- Be precise and explicit in AI prompts
- Structure prompts with clear context
- Break complex requirements into manageable chunks
- Test and iterate for optimal results

### 2. Security First
- Follow principle of least privilege for IAM roles
- Grant minimum necessary permissions
- Regular audit of access controls
- Never compromise security for convenience

### 3. Data Validation
- Always validate AI-generated code before production
- Implement thorough testing of transformations
- Validate data consistency and accuracy
- Double-check generated SQL queries

## Project Structure

```
aws-mcp-etl-pipeline/
├── README.md
├── docs/
│   ├── architecture.md
│   ├── setup-guide.md
│   └── troubleshooting.md
├── scripts/
│   ├── pyspark_etl_script.py
│   ├── data_quality_check.py
│   └── setup_infrastructure.sh
├── examples/
│   ├── use-case-1-prompts.md
│   └── use-case-2-prompts.md
└── iam/
    └── required-permissions.json
```

## Benefits

- **Time Reduction**: Days of coding work reduced to hours
- **Natural Language Interface**: Complex queries through conversational prompts
- **Automated Code Generation**: AI creates optimized SQL and PySpark scripts
- **Quality Assurance**: Built-in data validation and quality checks
- **Production Ready**: Generates parameterized scripts for production use

## Cleanup

To avoid charges, clean up resources after testing:

```bash
# Delete S3 buckets
aws s3 rb s3://conversationalai-demo-<account-id> --force

# Delete S3 Tables
# (Use conversational AI or AWS CLI)

# Delete Redshift Serverless workgroup
aws redshift-serverless delete-workgroup --workgroup-name demo-workgroup
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests and documentation
5. Submit a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

Based on the AWS blog post: "Build intelligent ETL pipelines using AWS Model Context Protocol and Amazon Q" by Avijit Goswami and Ajit Tandale.

## Support

For questions and support:
- Open an issue in this repository
- Check the [troubleshooting guide](./docs/troubleshooting.md)
- Review AWS MCP documentation
