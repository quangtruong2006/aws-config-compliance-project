#!/bin/bash
set -euo pipefail
export AWS_DEFAULT_REGION=us-east-1 AWS_REGION=us-east-1 AWS_PAGER=""

echo "===== IAM LABROLE VERIFICATION ====="
TZ=Asia/Ho_Chi_Minh date
echo "Region: us-east-1 (IAM is global)"
aws sts get-caller-identity --query Account --output text

aws iam get-role \
  --role-name LabRole \
  --query "Role.{RoleName:RoleName,ConfigTrusted:contains(AssumeRolePolicyDocument.Statement[].Principal.Service[], 'config.amazonaws.com')}" \
  --output table

echo "===== IAM CHECK COMPLETED ====="
