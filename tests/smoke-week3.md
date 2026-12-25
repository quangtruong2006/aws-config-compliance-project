# Kiểm tra tích hợp ngày 25/12/2026

AWS Academy Learner Lab, us-east-1. Giờ Việt Nam (UTC+7). CloudShell trả HTTP 200 khi bật Recorder lúc 16:05:04 và yêu cầu đánh giá lại cả bảy rule. Recorder chỉ ghi S3 Bucket, Security Group và EBS Volume. Trạng thái lúc 16:06:08 là SUCCESS.

| Rule | Lần chạy thành công (giờ) | Kết quả theo tài nguyên lúc 16:06:08 |
|---|---|---|
| custom-required-project-tags | 16:05:39 | COMPLIANT 16:05:44 |
| restricted-ssh | 16:05:32 | COMPLIANT 16:05:44 |
| encrypted-volumes | 16:05:36 | Không có kết quả cho ID cũ |
| s3-bucket-level-public-access-prohibited | 16:05:40 | COMPLIANT 16:05:40 |
| s3-bucket-public-read-prohibited | 16:05:38 | COMPLIANT 16:05:38 |
| s3-bucket-ssl-requests-only | 16:05:41 | COMPLIANT 16:05:41 |
| s3-bucket-versioning-enabled | 16:05:41 | COMPLIANT theo cấu hình cũ |

Hai cột lấy từ LastSuccessfulEvaluationTime và ResultRecordedTime. EC2 thử đã được kết thúc tuần 2. Truy vấn encrypted-volumes trả danh sách rỗng nên không tính kết quả ngày 21/12. Với Versioning, S3 đã trả Suspended từ 16:05:31 nhưng lúc 16:06:08 bản ghi Config gần nhất vẫn là Enabled ngày 21/12. Vì vậy bước SSM phải chờ thay đổi mới xuất hiện trong Config.

CloudWatch Logs của /aws/lambda/custom-required-project-tags lưu 7 ngày. Hai dòng REPORT trong lần kiểm tra đầu ghi 6279,04 ms và 249,61 ms, bộ nhớ tối đa 89/128 MB. Bộ lọc ERROR từ khi bật Recorder đến lần kiểm tra này trả 0 sự kiện. Kết quả chỉ áp dụng cho nhóm log và khoảng thời gian đã truy vấn.
