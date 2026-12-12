#!/bin/bash
set -euo pipefail
export AWS_DEFAULT_REGION=us-east-1 AWS_REGION=us-east-1 AWS_PAGER=""

echo "===== AWS CONFIG CLEANUP VERIFICATION ====="
TZ=Asia/Ho_Chi_Minh date
echo "Region: us-east-1"
aws sts get-caller-identity --query Account --output text

recorders=$(aws configservice describe-configuration-recorders \
  --query 'length(ConfigurationRecorders)' --output text)

channels=$(aws configservice describe-delivery-channels \
  --query 'length(DeliveryChannels)' --output text)

echo "Configuration Recorders: $recorders"
echo "Delivery Channels: $channels"

role_missing=0

if result=$(aws iam get-role --role-name AWSServiceRoleForConfig 2>&1); then
    echo "Service-linked role still exists."
elif [[ "$result" == *NoSuchEntity* ]]; then
    echo "Service-linked role does not exist."
    role_missing=1
else
    echo "$result"
    exit 1
fi

if [[ "$recorders" == 0 && "$channels" == 0 && "$role_missing" == 1 ]]; then
    echo "Cleanup verification: PASSED"
else
    echo "Cleanup verification: FAILED"
    exit 1
fi
