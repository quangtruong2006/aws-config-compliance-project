#!/bin/bash
set -euo pipefail
export AWS_DEFAULT_REGION=us-east-1 AWS_REGION=us-east-1 AWS_PAGER=""

VPC="vpc-0e3eb4c49ac567929"
SUBNET="subnet-0a858bf48350353b1"
SG="sg-06c721535f8497074"
BUCKET="config-test-24110367-01"

echo "===== INFRASTRUCTURE VERIFICATION ====="
TZ=Asia/Ho_Chi_Minh date
echo "Region: us-east-1"
aws sts get-caller-identity --query Account --output text

echo "===== VPC ====="
aws ec2 describe-vpcs --vpc-ids "$VPC" \
  --query 'Vpcs[].{ID:VpcId,CIDR:CidrBlock,State:State}' \
  --output table

echo "===== SUBNET ====="
aws ec2 describe-subnets --subnet-ids "$SUBNET" \
  --query 'Subnets[].{ID:SubnetId,CIDR:CidrBlock,AZ:AvailabilityZone,State:State}' \
  --output table

echo "===== SECURITY GROUP ====="
aws ec2 describe-security-groups --group-ids "$SG" \
  --query 'SecurityGroups[].{ID:GroupId,Inbound:length(IpPermissions),Outbound:length(IpPermissionsEgress)}' \
  --output table

echo "===== S3 PUBLIC ACCESS BLOCK ====="
aws s3api get-public-access-block --bucket "$BUCKET" \
  --output table

echo "===== EC2 RESOURCE TAGS ====="
aws ec2 describe-tags \
  --filters "Name=resource-id,Values=$VPC,$SUBNET,$SG" \
  --query 'Tags[].[ResourceId,Key,Value]' \
  --output table

echo "===== S3 TAGS ====="
aws s3api get-bucket-tagging --bucket "$BUCKET" \
  --output table

echo "===== VERIFICATION COMPLETED ====="
