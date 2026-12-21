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
- [ ] Có role Recorder được phép và có trust cho AWS Config.
- [ ] Chạy Recorder và kiểm thử đánh giá của 7 quy tắc trên AWS Config.
- [ ] Tích hợp Auto Remediation.
- [ ] Kiểm thử và đánh giá kết quả.

## Hạn chế hiện tại

CloudShell kiểm tra ngày 21/12/2026 tại `us-east-1` cho thấy `LabRole` tin cậy Lambda và thiếu trust cho AWS Config. Truy vấn IAM chưa tìm thấy role có principal dịch vụ AWS Config. Lambda đã trả `COMPLIANT` và `NON_COMPLIANT` khi gọi trực tiếp với `PutEvaluations TestMode`. Cần role Recorder phù hợp để AWS Config ghi nhận và đánh giá tài nguyên thật.

- [Cấu hình và trình tự triển khai](docs/week-2-setup.md)
- [Ma trận kiểm thử](tests/week-2-results.md)

## Sử dụng AI

ChatGPT hỗ trợ nghiên cứu, thiết kế kiến trúc, hướng dẫn triển khai và xử lý lỗi. Kết quả thực hành được kiểm tra trực tiếp trên AWS Learner Lab.

