# Setup Guide

Complete setup instructions for the AWS MCP ETL Pipeline project.

## Prerequisites

### 1. AWS Account Setup
- Active AWS account with appropriate permissions
- AWS CLI v2.27+ installed and configured
- Sufficient IAM permissions (see [required-permissions.json](../iam/required-permissions.json))

### 2. Development Environment
- Visual Studio Code (1.85.0 or higher)
- Amazon Q Developer extension installed
- Git for version control

### 3. AWS Services Access
- Amazon Redshift Serverless (or existing Redshift cluster)
- Amazon S3 access
- Amazon S3 Tables access
- AWS Glue (for metadata management)

## Installation Steps

### Step 1: Configure AWS CLI

```bash
# Install AWS CLI v2 (if not already installed)
curl "https://awscli.amazonaws.com/AWSCLIV2.pkg" -o "AWSCLIV2.pkg"
sudo installer -pkg AWSCLIV2.pkg -target /

# Configure AWS credentials
aws configure
# Enter your Access Key ID, Secret Access Key, Region, and output format
```

### Step 2: Install VS Code Extensions

1. Open Visual Studio Code
2. Install the Amazon Q Developer extension
3. Sign in with your AWS credentials

### Step 3: Install MCP Servers

Install each MCP server by clicking the installation links and following the prompts:

#### Redshift MCP Server
1. Visit: [Redshift MCP Server](https://github.com/aws-samples/mcp-server-redshift)
2. Click "Install on VS Studio" in the Installation section
3. Save the configuration when prompted

#### S3 Tables MCP Server
1. Visit: [S3 Tables MCP Server](https://github.com/aws-samples/mcp-server-s3-tables)
2. Click "Install on VS Studio" in the Installation section
3. Save the configuration when prompted

#### Data Processing MCP Server
1. Visit: [Data Processing MCP Server](https://github.com/aws-samples/mcp-server-data-processing)
2. Click "Install on VS Studio" in the Installation section
3. **Important**: Add `--allow-write` to the Arguments field
4. Save the configuration when prompted

### Step 4: Set Up AWS Infrastructure

Run the provided setup script to create necessary AWS resources:

```bash
# Clone this repository
git clone <your-repo-url>
cd aws-mcp-etl-pipeline

# Run the setup script
./scripts/setup_infrastructure.sh
```

The script will create:
- S3 buckets for data, reports, and scripts
- Optional Redshift Serverless workgroup
- Sample data for testing

### Step 5: Configure IAM Permissions

Create an IAM policy using the provided permissions file:

```bash
# Create IAM policy
aws iam create-policy \
    --policy-name MCPETLPipelinePolicy \
    --policy-document file://iam/required-permissions.json

# Attach policy to your user or role
aws iam attach-user-policy \
    --user-name YOUR_USERNAME \
    --policy-arn arn:aws:iam::ACCOUNT_ID:policy/MCPETLPipelinePolicy
```

## Verification

### Test MCP Server Installation

1. Open VS Code
2. Open Amazon Q Developer chat
3. Try these test prompts:

```
# Test Redshift connection
list all databases in redshift

# Test S3 access
list my s3 buckets

# Test data processing
show available data processing capabilities
```

### Test Infrastructure Setup

```bash
# Verify S3 buckets
aws s3 ls | grep conversationalai-etl

# Test Redshift connection (if created)
aws redshift-serverless get-workgroup --workgroup-name conversationalai-etl-workgroup

# Check sample data
aws s3 ls s3://conversationalai-etl-data-YOUR_ACCOUNT_ID/
```

## Configuration Files

### VS Code Settings

Add these settings to your VS Code `settings.json`:

```json
{
    "amazonQ.mcp.servers": {
        "redshift": {
            "command": "npx",
            "args": ["@aws-samples/mcp-server-redshift"]
        },
        "s3-tables": {
            "command": "npx",
            "args": ["@aws-samples/mcp-server-s3-tables"]
        },
        "data-processing": {
            "command": "npx",
            "args": ["@aws-samples/mcp-server-data-processing", "--allow-write"]
        }
    }
}
```

### Environment Variables

Set these environment variables for enhanced functionality:

```bash
export AWS_DEFAULT_REGION=us-east-1
export AWS_PROFILE=default
export MCP_LOG_LEVEL=info
```

## Troubleshooting

### Common Issues

#### MCP Server Not Found
**Problem**: VS Code can't find the MCP server
**Solution**: 
1. Ensure Node.js is installed
2. Run `npm install -g @aws-samples/mcp-server-redshift`
3. Restart VS Code

#### Permission Denied
**Problem**: AWS operations fail with permission errors
**Solution**:
1. Check IAM permissions
2. Verify AWS CLI configuration
3. Ensure correct region settings

#### Redshift Connection Failed
**Problem**: Can't connect to Redshift
**Solution**:
1. Verify workgroup is running
2. Check security group settings
3. Ensure proper IAM role for Redshift

#### S3 Tables Not Available
**Problem**: S3 Tables operations fail
**Solution**:
1. Verify S3 Tables is available in your region
2. Check IAM permissions for S3 Tables
3. Ensure proper service quotas

### Debug Mode

Enable debug logging for troubleshooting:

```bash
# Set debug environment variables
export MCP_LOG_LEVEL=debug
export AWS_CLI_LOG_LEVEL=debug

# Restart VS Code to apply changes
```

### Log Locations

Check these locations for logs:
- VS Code Developer Tools Console
- AWS CLI logs: `~/.aws/cli/cache/`
- MCP Server logs: Check VS Code output panel

## Next Steps

After successful setup:

1. Review the [use case examples](../examples/)
2. Try the provided prompts with your own data
3. Customize scripts for your specific requirements
4. Set up monitoring and alerting
5. Implement production best practices

## Support

For additional help:
- Check the [troubleshooting guide](troubleshooting.md)
- Review AWS MCP documentation
- Open an issue in this repository
