# Tái lập thử nghiệm S3 Versioning

Chạy từ CloudShell của Learner Lab tại us-east-1. Dùng bucket thử rỗng có tag Project, Owner và Environment=Lab. Không dùng bucket giao snapshot. Kiểm tra cả phiên bản cũ, delete marker và multipart upload trước mỗi lần thử. Giữ nguyên chính sách HTTPS và bốn cờ Block Public Access.

## Điều kiện ban đầu

1. Xác minh Recorder đúng dự án, ghi liên tục ba loại tài nguyên. Ghi trạng thái ban đầu trước khi bật. Kiểm tra Scope của s3-bucket-versioning-enabled phải có đúng một ComplianceResourceId trùng tên bucket. Mẫu managed rule tuần 2 chỉ khai báo loại tài nguyên nên cần bổ sung ID khi triển khai mới.
2. Kiểm tra LabRole có trust cho ssm.amazonaws.com và runbook [AWS-ConfigureS3BucketVersioning](https://docs.aws.amazon.com/systems-manager-automation-runbooks/latest/userguide/automation-aws-configures3bucketversioning.html) có phiên bản 1. Không tạo role hay chỉnh IAM. Dừng nếu đã có remediation.
3. Gán BUCKET bằng tên bucket đã kiểm tra. Khi chưa bật tự động, đổi Versioning sang Suspended trên bucket rỗng. Chờ get-compliance-details-by-config-rule trả NON_COMPLIANT đúng ID và mới hơn thời điểm thay đổi.

## Chạy thủ công rồi bật tự động

```bash
export AWS_DEFAULT_REGION=us-east-1
ROLE=$(aws iam get-role --role-name LabRole --query Role.Arn --output text)
MID=$(aws ssm start-automation-execution --document-name AWS-ConfigureS3BucketVersioning \
  --document-version 1 --parameters "BucketName=$BUCKET,VersioningState=Enabled,AutomationAssumeRole=$ROLE" \
  --query AutomationExecutionId --output text)
aws ssm get-automation-execution --automation-execution-id "$MID"
aws s3api get-bucket-versioning --bucket "$BUCKET"
```

Chờ Success, Enabled và kết quả COMPLIANT mới. Chạy từ thư mục gốc repo có boto3. Script chỉ xuất JSON sau khi đối chiếu điều kiện. Giữ file có ARN trong thư mục tạm của phiên Lab.

```bash
REQUEST=$(mktemp)
python3 remediation/prepare.py "$BUCKET" "$MID" > "$REQUEST" &&
  aws configservice put-remediation-configurations --remediation-configurations "file://$REQUEST"
aws configservice describe-remediation-configurations --config-rule-names s3-bucket-versioning-enabled
```

Kiểm tra FailedBatches rỗng và Automatic=true. Theo dõi một khoảng khi bucket còn đạt. Chỉ sau khi kiểm tra lại phạm vi và bucket rỗng, tạm dừng Versioning lần hai. Không gọi SSM bằng tay trong ca này. Đọc describe-remediation-execution-status, đối chiếu SSM execution mới, thời gian, tài nguyên, trạng thái S3 và đánh giá cuối. Nếu AWS từ chối, giữ nguyên quyền và ghi lỗi.

## Khôi phục

Gỡ riêng cấu hình remediation vừa tạo sau khi không còn execution đang chạy. Nếu S3 vẫn Suspended, bật lại Versioning và chờ COMPLIANT. Xác minh danh sách remediation rỗng, kiểm tra bốn cờ bảo vệ và dừng Recorder nếu ban đầu đã dừng. Giữ nguyên rule, Lambda và hạ tầng tuần 2.
