# AWS Config Compliance Monitoring & Auto Remediation

## Giới thiệu

- Đề tài: Đánh giá tuân thủ cấu hình với các quy tắc AWS Config.
- Môn học: Điện toán đám mây.
- Môi trường: AWS Academy Learner Lab.
- Region: us-east-1.

## Mục tiêu

- Theo dõi cấu hình tài nguyên AWS.
- Triển khai ít nhất 6 Managed Rules.
- Xây dựng 1 Custom Rule bằng AWS Lambda.
- Tự động khắc phục vi phạm bằng AWS Systems Manager Automation.
- Giám sát và đánh giá mức độ tuân thủ.

## Công nghệ sử dụng

AWS Config, Amazon EC2, Amazon EBS, Amazon S3, Amazon VPC, AWS IAM, AWS Lambda, AWS Systems Manager, Amazon CloudWatch và Python.

## Tiến độ

- [x] Khởi tạo môi trường Learner Lab.
- [x] Nghiên cứu và kiểm tra IAM LabRole.
- [x] Tạo VPC, Subnet và Security Group.
- [x] Tạo S3 Bucket kiểm thử.
- [x] Thiết kế sơ đồ kiến trúc dự kiến.
- [x] Sửa tag `Project` của Security Group và xác nhận lại trong Learner Lab.
- [x] Chuẩn bị Recorder, Delivery Channel, 6 Managed Rules và 1 Custom Rule dưới dạng JSON.
- [x] Triển khai Lambda custom rule và kiểm thử độc lập trên Learner Lab.
- [x] Xác minh `AWSServiceRoleForConfig` cho Recorder và giao snapshot vào S3.
- [x] Chạy và kiểm tra đánh giá thật của 6 managed rules và 1 custom rule trong Learner Lab.
- [ ] Tích hợp Auto Remediation.
- [ ] Kiểm thử tích hợp end-to-end với SSM Automation.

## Kết quả tuần 2

Ngày 21/12/2026 tại Learner Lab `us-east-1`, Recorder dùng `AWSServiceRoleForConfig` và giao snapshot vào S3 thành công. AWS Config lưu đủ 7 kết quả trên tài nguyên thử. Hai quy tắc S3 chuyển từ `NON_COMPLIANT` sang `COMPLIANT` sau khi bắt buộc HTTPS và bật Versioning. Lần đối chiếu cuối có 7/7 quy tắc `COMPLIANT`. Hai thay đổi S3 được áp dụng thủ công. SSM Automation nằm trong kế hoạch tuần 3.

- [Cấu hình và trình tự triển khai](docs/week-2-setup.md)
- [Ma trận kiểm thử](tests/week-2-results.md)

## Sử dụng AI

ChatGPT hỗ trợ nghiên cứu, thiết kế kiến trúc, hướng dẫn triển khai và xử lý lỗi. Kết quả thực hành được kiểm tra trực tiếp trên AWS Learner Lab.

