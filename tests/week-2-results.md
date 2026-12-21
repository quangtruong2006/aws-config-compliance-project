# Kết quả kiểm thử AWS Config tuần 2

Phiên bổ sung ngày **21/12/2026**, AWS Academy Learner Lab, vùng `us-east-1`. Giờ trong bảng dùng UTC+7.

| Kiểm tra | Kết quả |
|---|---|
| Recorder | `AWSServiceRoleForConfig` được AWS tạo và sử dụng. Recorder chạy với ba loại tài nguyên S3 Bucket, Security Group và EBS Volume. |
| Delivery Channel | Snapshot giao vào bucket S3 riêng lúc **11:47:46**, trạng thái `SUCCESS`. |
| Lambda độc lập | 10/10 unit test đạt. Hai lần gọi với payload mô phỏng và `PutEvaluations TestMode` trả `COMPLIANT` khi đủ tag, `NON_COMPLIANT` khi thiếu Owner. |
| Lambda tích hợp | Config gọi Lambda qua quyền resource-based và ghi đánh giá thật cho Security Group. TestMode đã được gỡ trước tích hợp. |
| Phạm vi SG và EBS | Security Group thử có 0 ingress. Volume gp3 8 GB mã hóa gắn vào EC2 thử không có IP công khai. |

## Đánh giá tài nguyên thật

Bảng lấy trường `ComplianceType` và `ResultRecordedTime` qua `aws configservice get-compliance-details-by-config-rule`, lọc theo ID tài nguyên trong phạm vi từng rule. Bản ghi công khai dùng tên đại diện tài nguyên. [Dữ liệu TSV](../evidence/week-2/config-evaluations.tsv).

| Rule | Tài nguyên | Trước khi sửa S3 | Lần đối chiếu cuối |
|---|---|---|---|
| `s3-bucket-level-public-access-prohibited` | Test S3 bucket | `COMPLIANT` 11:48:21 | `COMPLIANT` 11:53:41 |
| `s3-bucket-public-read-prohibited` | Test S3 bucket | `COMPLIANT` 11:49:14 | `COMPLIANT` 11:53:41 |
| `s3-bucket-ssl-requests-only` | Test S3 bucket | `NON_COMPLIANT` 11:48:21 | `COMPLIANT` 11:53:41 |
| `s3-bucket-versioning-enabled` | Test S3 bucket | `NON_COMPLIANT` 11:51:25 | `COMPLIANT` 11:53:41 |
| `restricted-ssh` | Test security group | Chờ đánh giá | `COMPLIANT` 11:53:13 |
| `custom-required-project-tags` | Test security group | Chờ đánh giá | `COMPLIANT` 11:53:12 |
| `encrypted-volumes` | Test EBS volume | Chờ đánh giá | `COMPLIANT` 11:53:14 |

Hai rule S3 báo vi phạm vì bucket thiếu chính sách bắt buộc HTTPS và chưa bật Versioning. Đã thêm `Deny` cho yêu cầu `aws:SecureTransport=false` và bật Versioning trên cùng bucket. Config thu cấu hình thay đổi lúc 11:52:59 và ghi cả hai rule `COMPLIANT` lúc 11:53:41. Đây là kiểm thử khắc phục thủ công. Các ca SSH và truy cập công khai kiểm tra cấu hình đang được bảo vệ.

Lần đọc cuối xác nhận **7/7 `COMPLIANT`**. Sau khi lưu kết quả, Recorder dừng lúc 11:54:37 và EC2 thử nghiệm chuyển sang `terminated`. Cấu hình SSM Automation và kiểm thử khắc phục tự động còn ở kế hoạch tuần 3.
