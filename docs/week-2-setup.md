# Cấu hình AWS Config và Lambda

## Thông số và điều kiện triển khai

| Thành phần | Thiết lập |
|---|---|
| Môi trường | AWS Academy Learner Lab, `us-east-1` |
| Recorder | `aws-config-compliance-recorder`, ghi liên tục `AWS::S3::Bucket`, `AWS::EC2::SecurityGroup`, `AWS::EC2::Volume` |
| Delivery channel | S3 riêng tư, tiền tố `config`, bucket được xác nhận trước khi điền `s3BucketName` |
| Lambda | `custom-required-project-tags`, Python 3.13, handler `lambda_function.lambda_handler`, execution role `LabRole` |
| Tag dự án | `Project=AWS-Config-Compliance`, `Owner=24110367` |

### IAM cho Recorder

- Quản trị Lab cần cung cấp role cho Recorder trong tài khoản Lab, với trust `config.amazonaws.com` giới hạn theo tài khoản và vùng, quyền đọc cấu hình của ba loại tài nguyên và quyền ghi vào đích delivery. Người triển khai cần `iam:PassRole` đối với role đó. [Quyền của role AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/iamrole-permissions.html)
- Giữ bốn tùy chọn S3 Block Public Access. Xác minh chính sách bucket và đường dẫn `config/AWSLogs/<account-id>/Config/` tương ứng với phương án IAM được duyệt. Bucket delivery cũ hiện có ít nhất một object, bảo vệ truy cập công khai được bật và chưa có TagSet. Kiểm tra dữ liệu và quyền ghi trước khi quyết định dùng lại. [Quyền bucket của Delivery Channel](https://docs.aws.amazon.com/config/latest/developerguide/s3-bucket-policy.html)
- `LabRole` đã được xác minh cho Lambda bằng hai lần gọi trực tiếp dùng `PutEvaluations` TestMode. `GetResourceConfigHistory` được IAM Policy Simulator đánh giá `allowed` cho role này. Kiểm thử lịch sử cấu hình thật cần Recorder có dữ liệu.

## Trình tự sau khi có role Recorder

1. Mở CloudShell từ **AWS Management Console** của phiên Lab, kiểm tra `aws sts get-caller-identity` và vùng `us-east-1`. Kiểm tra `describe-configuration-recorders` và `describe-delivery-channels` trước khi tạo. AWS giới hạn một customer-managed Recorder mỗi tài khoản và Region. [PutConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_PutConfigurationRecorder.html)
2. Tạo bản sao cục bộ của [`recorder.json`](../config/recorder.json) và [`delivery-channel.json`](../config/delivery-channel.json), điền role ARN và tên bucket phù hợp. Dùng các tệp đã điền theo thứ tự sau.

   ```bash
   aws configservice put-configuration-recorder --region us-east-1 \
     --configuration-recorder file://recorder.lab.json \
     --tags Key=Project,Value=AWS-Config-Compliance Key=Owner,Value=24110367
   aws configservice put-delivery-channel --region us-east-1 \
     --delivery-channel file://delivery-channel.lab.json
   aws configservice start-configuration-recorder --region us-east-1 \
     --configuration-recorder-name aws-config-compliance-recorder
   aws configservice describe-configuration-recorder-status --region us-east-1
   aws configservice describe-delivery-channel-status --region us-east-1
   ```

3. Xác nhận `recording=true`, đối chiếu trạng thái ghi và lần giao dữ liệu. Đối với từng [managed rule](../config/managed-rules/), tạo bản sao mẫu và đặt `Scope.ComplianceResourceId` bằng ID tài nguyên test thuộc loại đã nêu. Dùng `aws configservice put-config-rule --region us-east-1 --config-rule file://rule.lab.json --tags Key=Project,Value=AWS-Config-Compliance Key=Owner,Value=24110367`. Kiểm tra `describe-config-rule-evaluation-status` trước khi ghi kết luận. [Danh sách AWS Config Managed Rules](https://docs.aws.amazon.com/config/latest/developerguide/managed-rules-by-aws-config.html)
4. Dùng Lambda đã triển khai nếu `State=Active`, handler đúng và biến `CONFIG_EVALUATION_TEST_MODE` đã được gỡ. Thay hai chỗ trống trong [`custom-rule.json`](../config/custom-rule.json) bằng ARN Lambda và ID SG test. Cho AWS Config gọi đúng Lambda bằng resource-based permission `lambda:InvokeFunction` với principal `config.amazonaws.com` và ràng buộc tài khoản nguồn, rồi tạo rule. Kiểm tra trigger và xem [ma trận](../tests/week-2-results.md) để đối chiếu từng `ResourceId` và thời gian đánh giá. [AWS Config Custom Lambda Rules](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_develop-rules_lambda-functions.html)

## Kiểm thử riêng Lambda

```bash
python -m unittest discover -s tests -v
```

Gói triển khai ZIP có `lambda_function.py` ở gốc. Runtime cung cấp `boto3`. Payload mẫu nằm trong [`tests/fixtures`](../tests/fixtures/) và dùng cho gọi trực tiếp khi biến môi trường `CONFIG_EVALUATION_TEST_MODE=true`. Gỡ biến này sau ca thử và kiểm tra lại `get-function-configuration` trước khi nối AWS Config. Bản ghi `TestMode` chỉ xác nhận lời gọi API trong chế độ kiểm thử. [PutEvaluations](https://docs.aws.amazon.com/config/latest/APIReference/API_PutEvaluations.html)
