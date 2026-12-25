# Kết quả tích hợp ngày 25/12/2026

AWS Academy Learner Lab · us-east-1 · UTC+7. Phạm vi thử là một bucket rỗng có tag dự án. ID tài nguyên và thông tin đăng nhập không được đưa vào bảng công khai. Ảnh gốc dành riêng cho cổng báo cáo.

| Kiểm tra | Kết quả | Quan sát |
|---|---|---|
| [Smoke test](smoke-week3.md) | 6 có dữ liệu, 1 thiếu tài nguyên | 7 lần chạy rule thành công. Không có đánh giá cho ID volume đã dọn từ tuần 2. |
| SSM thủ công | PASS | Suspended 16:05:31, NON_COMPLIANT 16:07:11, Success 16:07:12, COMPLIANT 16:09:20. |
| Đối chứng khi đạt | PASS trong 10 giây quan sát | Automatic=true lúc 16:09:23. Đến 16:09:33 chỉ có execution thủ công. |
| Config tự khắc phục | PASS | Suspended 16:09:33, Config thu lúc 16:11:08 và ghi NON_COMPLIANT lúc 16:11:41. ConfigureVersioning SUCCEEDED. S3 Enabled lúc kiểm tra 16:12:40, Config thu lúc 16:14:04 rồi ghi COMPLIANT lúc 16:14:37. |
| Kiểm tra phạm vi | PASS trong phạm vi đối chiếu | Hai execution đều trỏ cùng bucket thử. Bốn cờ Block Public Access vẫn bật. Bốn rule S3 và hai rule SG đạt. Không kiểm kê mọi tài nguyên ngoài dự án. |
| Giám sát | PASS | Log Lambda lưu 7 ngày. Bộ lọc ERROR từ 16:05:04 đến khoảng 16:14:39 trả 0 dòng. |
| Khôi phục | PASS | Gỡ remediation và dừng Recorder lúc 16:15:10. Lúc 16:15:22 còn 7 rule, recording=false, remediation rỗng, bucket rỗng và Enabled. Lab chuyển Terminated. |

## Bằng chứng SSM

| Nguồn | Execution ID | Bắt đầu | Kết thúc | Trạng thái |
|---|---|---|---|---|
| Gọi trực tiếp | 769649e6-a63b-4405-9286-e2ca9c4b7aa9 | 16:07:11.732 | 16:07:12.437 | Success |
| AWSServiceRoleForConfigRemediation | f94ded3f-a87e-4e11-97b0-1832d1e76375 | 16:12:22.654 | 16:12:23.444 | Success |

Ca tự động mất 5 phút 04 giây từ lúc đổi cấu hình đến khi Config ghi đạt. Trong đó SSM chạy 0,790 giây. Đây là một lần đo. Trạng thái Enabled trên S3 xuất hiện trước kết quả đánh giá mới.

Recorder chạy khoảng 10 phút 06 giây. Không tạo EC2 hay EBS mới. Vocareum hiển thị Used $0 of $50 khi kết thúc. Chỉ số hiển thị này chưa xác định được chi phí riêng của phiên.

Chạy lại kiểm thử cục bộ bằng `python -m unittest discover -s tests -v`. Kết quả ngày 25/12 là 10 ca Lambda và 7 ca chuẩn bị remediation đều đạt.
