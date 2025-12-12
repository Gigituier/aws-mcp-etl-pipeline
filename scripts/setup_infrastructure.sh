#!/bin/bash

# AWS MCP ETL Pipeline Infrastructure Setup Script
# This script sets up the basic AWS infrastructure needed for the project

set -e

# Configuration
ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
REGION=$(aws configure get region)
PROJECT_NAME="conversationalai-etl"

echo "Setting up AWS MCP ETL Pipeline infrastructure..."
echo "Account ID: $ACCOUNT_ID"
echo "Region: $REGION"

# Create S3 buckets
echo "Creating S3 buckets..."

# Main data bucket
MAIN_BUCKET="${PROJECT_NAME}-data-${ACCOUNT_ID}"
aws s3 mb "s3://${MAIN_BUCKET}" --region "$REGION" || echo "Bucket may already exist"

# Reports bucket
REPORTS_BUCKET="${PROJECT_NAME}-reports-${ACCOUNT_ID}"
aws s3 mb "s3://${REPORTS_BUCKET}" --region "$REGION" || echo "Bucket may already exist"

# Scripts bucket
SCRIPTS_BUCKET="${PROJECT_NAME}-scripts-${ACCOUNT_ID}"
aws s3 mb "s3://${SCRIPTS_BUCKET}" --region "$REGION" || echo "Bucket may already exist"

echo "S3 buckets created:"
echo "- Data: s3://${MAIN_BUCKET}"
echo "- Reports: s3://${REPORTS_BUCKET}"
echo "- Scripts: s3://${SCRIPTS_BUCKET}"

# Create Redshift Serverless workgroup (optional)
read -p "Do you want to create a Redshift Serverless workgroup? (y/n): " create_redshift

if [[ $create_redshift == "y" || $create_redshift == "Y" ]]; then
    WORKGROUP_NAME="${PROJECT_NAME}-workgroup"
    
    echo "Creating Redshift Serverless workgroup: $WORKGROUP_NAME"
    
    aws redshift-serverless create-workgroup \
        --workgroup-name "$WORKGROUP_NAME" \
        --base-capacity 8 \
        --enhanced-vpc-routing false \
        --publicly-accessible true \
        --region "$REGION" || echo "Workgroup may already exist"
    
    echo "Redshift Serverless workgroup created: $WORKGROUP_NAME"
fi

# Upload scripts to S3
echo "Uploading scripts to S3..."
aws s3 cp pyspark_etl_script.py "s3://${SCRIPTS_BUCKET}/scripts/" || echo "Script upload failed"
aws s3 cp data_quality_check.py "s3://${SCRIPTS_BUCKET}/scripts/" || echo "Script upload failed"

# Create sample data (optional)
read -p "Do you want to create sample data for testing? (y/n): " create_sample

if [[ $create_sample == "y" || $create_sample == "Y" ]]; then
    echo "Creating sample data..."
    
    # Create sample CSV data
    cat > sample_order_data.csv << EOF
o_orderkey,o_custkey,o_orderstatus,o_totalprice,o_orderdate,o_orderpriority,c_custkey,c_name,c_address,c_phone
1,1,O,173665.47,1996-01-02,5-LOW,1,Customer#000000001,IVhzIApeRb ot,25-989-741-2988
2,2,O,46929.18,1996-12-01,1-URGENT,2,Customer#000000002,XSTf4,23-768-687-3665
3,3,F,193846.25,1993-10-14,5-LOW,3,Customer#000000003,MG9kdTD2WBHm,11-719-748-3364
4,4,O,32151.78,1995-10-11,5-LOW,4,Customer#000000004,XxVSJsLAGtn,14-128-190-5944
5,5,F,144659.20,1994-07-30,5-LOW,5,Customer#000000005,KvpyuHCplrB84WgAiGV6sYpZq7Tj,13-750-942-6364
EOF
    
    aws s3 cp sample_order_data.csv "s3://${MAIN_BUCKET}/order_customer_data_sample.csv"
    rm sample_order_data.csv
    
    echo "Sample data uploaded to s3://${MAIN_BUCKET}/order_customer_data_sample.csv"
fi

echo ""
echo "=== Setup Complete ==="
echo "Buckets created:"
echo "- s3://${MAIN_BUCKET}"
echo "- s3://${REPORTS_BUCKET}"
echo "- s3://${SCRIPTS_BUCKET}"
echo ""
echo "Next steps:"
echo "1. Install MCP servers in VS Code"
echo "2. Configure Amazon Q Developer"
echo "3. Start using conversational AI for ETL tasks"
echo ""
echo "Cleanup command:"
echo "aws s3 rb s3://${MAIN_BUCKET} --force"
echo "aws s3 rb s3://${REPORTS_BUCKET} --force"
echo "aws s3 rb s3://${SCRIPTS_BUCKET} --force"
