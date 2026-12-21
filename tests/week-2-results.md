# Kiểm thử AWS Config tuần 2

Phiên thực hành bổ sung diễn ra ngày 21/12/2026 tại AWS Academy Learner Lab, vùng `us-east-1`.

| Kiểm tra | Kết quả |
|---|---|
| Hạ tầng tuần 1 | VPC và subnet ở trạng thái `available`. SG thử nghiệm có 0 ingress. Bucket test bật cả bốn tùy chọn Block Public Access. |
| Sửa tag SG | Sửa `Project` từ `AWS-Config-Complian` thành `AWS-Config-Compliance`. |
| IAM Recorder | `LabRole` có trust Lambda. Truy vấn role tin cậy AWS Config trả danh sách rỗng. Recorder, Delivery Channel và các rule còn chờ quyền. |
| Kiểm thử cục bộ | 10/10 unit test qua. Lệnh `python -m unittest discover -s tests -v`. |
| Gọi Lambda trực tiếp | Hai lần gọi tại Learner Lab trả HTTP 200, `FunctionError=null`, lần lượt `COMPLIANT` và `NON_COMPLIANT`. Payload mô phỏng trường hợp đủ tag và thiếu Owner. |
| Trạng thái cuối phiên | Biến TestMode đã gỡ. Lambda còn ở trạng thái Active, CloudWatch Logs giữ 7 ngày. |

Các ca Lambda sử dụng `PutEvaluations TestMode`. Cần chạy đánh giá trên AWS Config sau khi có Recorder để kiểm chứng 6 managed rules và Custom Rule trên tài nguyên thật. Ảnh và log CLI gốc được lưu để nộp riêng trên cổng đề tài.
