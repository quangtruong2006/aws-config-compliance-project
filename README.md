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
- [x] Tích hợp Auto Remediation cho S3 Versioning.
- [x] Kiểm thử tích hợp end-to-end với SSM Automation.

## Kết quả tuần 2

Ngày 21/12/2026 tại Learner Lab `us-east-1`, Recorder dùng `AWSServiceRoleForConfig` và giao snapshot vào S3 thành công. AWS Config lưu đủ 7 kết quả trên tài nguyên thử. Hai quy tắc S3 chuyển từ `NON_COMPLIANT` sang `COMPLIANT` sau khi bắt buộc HTTPS và bật Versioning. Lần đối chiếu cuối có 7/7 quy tắc `COMPLIANT`. Hai thay đổi S3 được áp dụng thủ công. SSM Automation nằm trong kế hoạch tuần 3.

- [Cấu hình và trình tự triển khai](docs/week-2-setup.md)
- [Ma trận kiểm thử](tests/week-2-results.md)

## Tuần 3 · Tích hợp và giám sát

Ngày 25/12/2026, AWS Config phát hiện Versioning bị tạm dừng trên bucket thử lúc 16:11:41. Dịch vụ tự gọi Systems Manager Automation lúc 16:12:22 và hoàn thành bước ConfigureVersioning lúc 16:12:23. Thử nghiệm dùng một rule giới hạn theo tên bucket. Bucket nhận snapshot và Security Group nằm ngoài phạm vi sửa.

- [Sơ đồ luồng triển khai](architecture/week-3.md)
- [Hướng dẫn kiểm thử và khôi phục](docs/week-3-setup.md)
- [Điều kiện tạo cấu hình SSM](remediation/prepare.py)
- [Kiểm tra 7 rule và CloudWatch](tests/smoke-week3.md)
- [Đối chiếu hai ca khắc phục](tests/week-3-results.md)

## Sử dụng AI

ChatGPT hỗ trợ nghiên cứu, thiết kế kiến trúc, hướng dẫn triển khai và xử lý lỗi. Tuần 3, Codex viết mã và kiểm thử, thao tác CloudShell trên Learner Lab, đối chiếu dữ liệu AWS và soạn tài liệu.

