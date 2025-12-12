#!/usr/bin/env python3
"""
Data Quality Check Script for ETL Pipeline
Generated using AWS MCP and Amazon Q conversational AI

Performs comprehensive data validation on CSV files in S3 bucket.
"""

import boto3
import pandas as pd
import json
from datetime import datetime
import sys

def perform_quality_check(bucket_name, output_bucket=None):
    """
    Perform data quality checks on CSV files in S3 bucket
    """
    s3_client = boto3.client('s3')
    
    # List all CSV files in the bucket
    try:
        response = s3_client.list_objects_v2(Bucket=bucket_name)
        csv_files = [obj['Key'] for obj in response.get('Contents', []) 
                    if obj['Key'].endswith('.csv')]
    except Exception as e:
        print(f"Error listing bucket contents: {e}")
        return None

    if not csv_files:
        print(f"No CSV files found in bucket: {bucket_name}")
        return None

    quality_report = {
        "timestamp": datetime.now().isoformat(),
        "bucket": bucket_name,
        "files_analyzed": len(csv_files),
        "file_reports": []
    }

    for file_key in csv_files:
        print(f"Analyzing file: {file_key}")
        
        try:
            # Read CSV file from S3
            obj = s3_client.get_object(Bucket=bucket_name, Key=file_key)
            df = pd.read_csv(obj['Body'])
            
            file_report = {
                "file_name": file_key,
                "total_records": len(df),
                "total_columns": len(df.columns),
                "columns": list(df.columns),
                "data_types": df.dtypes.to_dict(),
                "null_counts": df.isnull().sum().to_dict(),
                "duplicate_records": df.duplicated().sum(),
                "memory_usage_mb": df.memory_usage(deep=True).sum() / 1024 / 1024
            }
            
            # Check for data quality issues
            issues = []
            
            # Check for high null percentages
            for col, null_count in file_report["null_counts"].items():
                null_percentage = (null_count / len(df)) * 100
                if null_percentage > 50:
                    issues.append(f"Column '{col}' has {null_percentage:.1f}% null values")
            
            # Check for duplicate records
            if file_report["duplicate_records"] > 0:
                issues.append(f"Found {file_report['duplicate_records']} duplicate records")
            
            # Check for empty dataframe
            if len(df) == 0:
                issues.append("File contains no data records")
            
            file_report["quality_issues"] = issues
            file_report["quality_score"] = max(0, 100 - len(issues) * 10)
            
            quality_report["file_reports"].append(file_report)
            
        except Exception as e:
            error_report = {
                "file_name": file_key,
                "error": str(e),
                "quality_score": 0
            }
            quality_report["file_reports"].append(error_report)

    # Calculate overall quality score
    valid_scores = [report.get("quality_score", 0) for report in quality_report["file_reports"]]
    quality_report["overall_quality_score"] = sum(valid_scores) / len(valid_scores) if valid_scores else 0
    
    # Generate recommendations
    recommendations = []
    if quality_report["overall_quality_score"] < 80:
        recommendations.append("Review data quality issues before production use")
    if any("duplicate" in str(report.get("quality_issues", [])) for report in quality_report["file_reports"]):
        recommendations.append("Consider deduplication process")
    if any("null" in str(report.get("quality_issues", [])) for report in quality_report["file_reports"]):
        recommendations.append("Implement null value handling strategy")
    
    quality_report["recommendations"] = recommendations
    
    # Save report to output bucket if specified
    if output_bucket:
        report_key = f"quality_reports/quality_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        try:
            s3_client.put_object(
                Bucket=output_bucket,
                Key=report_key,
                Body=json.dumps(quality_report, indent=2, default=str),
                ContentType='application/json'
            )
            print(f"Quality report saved to s3://{output_bucket}/{report_key}")
        except Exception as e:
            print(f"Error saving report: {e}")
    
    return quality_report

def main():
    if len(sys.argv) < 2:
        print("Usage: python data_quality_check.py <source_bucket> [output_bucket]")
        sys.exit(1)
    
    source_bucket = sys.argv[1]
    output_bucket = sys.argv[2] if len(sys.argv) > 2 else None
    
    print(f"Starting data quality check for bucket: {source_bucket}")
    
    report = perform_quality_check(source_bucket, output_bucket)
    
    if report:
        print("\n=== QUALITY REPORT SUMMARY ===")
        print(f"Files analyzed: {report['files_analyzed']}")
        print(f"Overall quality score: {report['overall_quality_score']:.1f}/100")
        
        if report['recommendations']:
            print("\nRecommendations:")
            for rec in report['recommendations']:
                print(f"- {rec}")
        
        print(f"\nDetailed report: {json.dumps(report, indent=2, default=str)}")

if __name__ == "__main__":
    main()
