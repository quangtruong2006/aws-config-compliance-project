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
- [ ] Hoàn thiện quyền triển khai AWS Config.
- [ ] Triển khai Managed Rules và Custom Rule.
- [ ] Tích hợp Auto Remediation.
- [ ] Kiểm thử và đánh giá kết quả.

## Hạn chế hiện tại

LabRole chưa có quan hệ tin cậy với AWS Config. Phương án Service-linked Role không được giảng viên chấp thuận. Cần xác định phương án IAM phù hợp trước khi tiếp tục triển khai AWS Config.

## Sử dụng AI

ChatGPT hỗ trợ nghiên cứu, thiết kế kiến trúc, hướng dẫn triển khai và xử lý lỗi. Kết quả thực hành được kiểm tra trực tiếp trên AWS Learner Lab.
