# Cấu hình AWS Config và Lambda

## Thông số và điều kiện triển khai

| Thành phần | Thiết lập |
|---|---|
| Môi trường | AWS Academy Learner Lab, `us-east-1` |
| Recorder | `aws-config-compliance-recorder`, ghi liên tục `AWS::S3::Bucket`, `AWS::EC2::SecurityGroup`, `AWS::EC2::Volume` |
| Delivery channel | S3 riêng tư, tiền tố `config`, bucket được xác nhận trước khi điền `s3BucketName` |
| Lambda | `custom-required-project-tags`, Python 3.13, handler `lambda_function.lambda_handler`, execution role `LabRole` |
| Tag dự án | `Project=AWS-Config-Compliance`, `Owner` lấy từ tag của nhóm |

### IAM cho Recorder

- Lần triển khai 21/12/2026 trong Learner Lab sử dụng `AWSServiceRoleForConfig`, service-linked role với trust `config.amazonaws.com`. Xác minh bằng `aws iam get-role --role-name AWSServiceRoleForConfig`. Khi Lab cho phép và role chưa có, tạo bằng `aws iam create-service-linked-role --aws-service-name config.amazonaws.com`. Dùng ARN trả về cho Recorder. [Service-linked role của AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/using-service-linked-roles-config.html)
- Delivery Channel dùng bucket S3 riêng với bốn tùy chọn Block Public Access. Bucket policy cấp quyền delivery cho dịch vụ AWS Config, giới hạn theo tài khoản nguồn và đích ghi `config/AWSLogs/<account-id>/Config/*`. Kiểm tra `configSnapshotDeliveryInfo.lastStatus` sau `deliver-config-snapshot`. [Quyền bucket của Delivery Channel](https://docs.aws.amazon.com/config/latest/developerguide/s3-bucket-policy.html)
- Lambda dùng execution role `LabRole`. Quyền gọi Lambda của AWS Config được đặt trong resource policy của function với tài khoản nguồn tương ứng.

## Trình tự triển khai

1. Mở CloudShell từ **AWS Management Console** của phiên Lab, kiểm tra `aws sts get-caller-identity` và vùng `us-east-1`. Kiểm tra `describe-configuration-recorders` và `describe-delivery-channels` trước khi tạo. AWS giới hạn một customer-managed Recorder mỗi tài khoản và Region. [PutConfigurationRecorder](https://docs.aws.amazon.com/config/latest/APIReference/API_PutConfigurationRecorder.html)
2. Tạo bản sao cục bộ của [`recorder.json`](../config/recorder.json) và [`delivery-channel.json`](../config/delivery-channel.json), điền role ARN và tên bucket phù hợp. Đặt `PROJECT_OWNER` theo tag Owner của nhóm. Dùng các tệp đã điền theo thứ tự sau.

   ```bash
   aws configservice put-configuration-recorder --region us-east-1 \
     --configuration-recorder file://recorder.lab.json \
     --tags Key=Project,Value=AWS-Config-Compliance "Key=Owner,Value=$PROJECT_OWNER"
   aws configservice put-delivery-channel --region us-east-1 \
     --delivery-channel file://delivery-channel.lab.json
   aws configservice start-configuration-recorder --region us-east-1 \
     --configuration-recorder-name aws-config-compliance-recorder
   aws configservice describe-configuration-recorder-status --region us-east-1
   aws configservice describe-delivery-channel-status --region us-east-1
   ```

3. Xác nhận `recording=true`, đối chiếu trạng thái ghi và lần giao dữ liệu. Đối với từng [managed rule](../config/managed-rules/), tạo bản sao mẫu và đặt `Scope.ComplianceResourceId` bằng ID tài nguyên test thuộc loại đã nêu. Dùng `aws configservice put-config-rule --region us-east-1 --config-rule file://rule.lab.json --tags Key=Project,Value=AWS-Config-Compliance "Key=Owner,Value=$PROJECT_OWNER"`. Kiểm tra `describe-config-rule-evaluation-status` trước khi ghi kết luận. [Danh sách AWS Config Managed Rules](https://docs.aws.amazon.com/config/latest/developerguide/managed-rules-by-aws-config.html)
4. Dùng Lambda đã triển khai nếu `State=Active`, handler đúng và biến `CONFIG_EVALUATION_TEST_MODE` đã được gỡ. Thay hai chỗ trống trong [`custom-rule.json`](../config/custom-rule.json) bằng ARN Lambda và ID SG test. Cho AWS Config gọi đúng Lambda bằng resource-based permission `lambda:InvokeFunction` với principal `config.amazonaws.com` và ràng buộc tài khoản nguồn, rồi tạo rule. Kiểm tra trigger và dùng `aws configservice get-compliance-details-by-config-rule --config-rule-name <rule>` để đối chiếu `ResourceId`, `ComplianceType` và `ResultRecordedTime` theo [ma trận](../tests/week-2-results.md). [AWS Config Custom Lambda Rules](https://docs.aws.amazon.com/config/latest/developerguide/evaluate-config_develop-rules_lambda-functions.html)

5. Với `encrypted-volumes`, dùng volume gp3 mã hóa gắn vào EC2 thử nghiệm. Đối chiếu thuộc tính `Encrypted` và trạng thái attachment. Với S3, kiểm tra lại bucket policy và Versioning sau khi đánh giá phát hiện vi phạm. Chờ Config thu configuration item mới trước khi kết luận kết quả lần sau.
6. Lưu kết quả của cả bảy rule trước khi dừng Recorder và dọn EC2 thử nghiệm. Khi chạy lại ca EBS, cập nhật phạm vi của rule theo ID volume thử mới.

## Kiểm thử riêng Lambda

```bash
python -m unittest discover -s tests -v
```

Gói triển khai ZIP có `lambda_function.py` ở gốc. Runtime cung cấp `boto3`. Payload mẫu nằm trong [`tests/fixtures`](../tests/fixtures/) và dùng cho gọi trực tiếp khi biến môi trường `CONFIG_EVALUATION_TEST_MODE=true`. Gỡ biến này sau ca thử và kiểm tra lại `get-function-configuration` trước khi nối AWS Config. Bản ghi `TestMode` chỉ xác nhận lời gọi API trong chế độ kiểm thử. [PutEvaluations](https://docs.aws.amazon.com/config/latest/APIReference/API_PutEvaluations.html)
