# BÁO CÁO TIẾN ĐỘ TUẦN 1 — AWS CONFIG

## 1. Thông tin đề tài

- Sinh viên: Nguyễn Quang Trường
- MSSV: 24110367
- Môn học: Điện toán đám mây
- Đề tài: Đánh giá tuân thủ cấu hình với các quy tắc AWS Config
- Nhóm đề tài: Bảo mật & Tuân thủ
- Tuần thực hiện: Tuần 1
- Ngày báo cáo: 11/12/2026
- Môi trường: AWS Academy Learner Lab, Region `us-east-1` (N. Virginia)
- Thời gian thực hiện: 12h
- Repository: [aws-config-compliance-project](https://github.com/quangtruong2006/aws-config-compliance-project)

## 2. Mục tiêu tuần 1

Tuần đầu tiên tập trung xác định phạm vi bài toán đánh giá tuân thủ cấu hình AWS, tìm hiểu các dịch vụ liên quan và chuẩn bị môi trường triển khai. Các trường hợp kiểm tra hướng tới gồm S3 có quyền truy cập công khai, EBS chưa được mã hóa và Security Group mở SSH không phù hợp.

Các sản phẩm mục tiêu của toàn đề tài là AWS Config Configuration Recorder, tối thiểu 6 Managed Rules, 1 Lambda Custom Rule, tài nguyên thử nghiệm tuân thủ và không tuân thủ, khắc phục tự động thông qua Systems Manager Automation và báo cáo kết quả tuân thủ. Trong tuần 1, trọng tâm là cơ sở hạ tầng, quyền truy cập, thiết kế kiến trúc và minh chứng thực hành; các sản phẩm chức năng chưa được triển khai hoàn chỉnh.

Minh chứng: [README mô tả mục tiêu và tiến độ](https://github.com/quangtruong2006/aws-config-compliance-project/blob/c42d876448bc990e5372fbafc68889e58f51f875/README.md).

## 3. Các công việc và kết quả có minh chứng

| STT | Công việc | Kết quả tại thời điểm chụp | Link file/commit cụ thể |
|---|---|---|---|
| 1 | Xác định mục tiêu, dịch vụ và phạm vi đề tài | Đã có README mô tả AWS Config, EC2, EBS, S3, VPC, IAM, Lambda, Systems Manager, CloudWatch và Python | [README.md](https://github.com/quangtruong2006/aws-config-compliance-project/blob/c42d876448bc990e5372fbafc68889e58f51f875/README.md) |
| 2 | Khởi động Learner Lab | Phiên Lab hoạt động; giao diện hiển thị Used $0 of $50 tại thời điểm chụp | [01-learner-lab.png](https://github.com/quangtruong2006/aws-config-compliance-project/blob/cc59000a97fe91fa435ed9bdab4d497a87efe138/evidence/week-1/01-learner-lab.png) |
| 3 | Thiết kế kiến trúc mục tiêu | Có sơ đồ Draw.io do AI hỗ trợ tạo, phân biệt tài nguyên đã tạo, thành phần đang vướng IAM và thành phần dự kiến | [AWS-Config-Architecture.drawio](https://github.com/quangtruong2006/aws-config-compliance-project/blob/cc59000a97fe91fa435ed9bdab4d497a87efe138/architecture/AWS-Config-Architecture.drawio) |
| 4 | Tạo VPC | `config-project-vpc`, Available, CIDR `10.0.0.0/16` | [02-vpc.png](https://github.com/quangtruong2006/aws-config-compliance-project/blob/cc59000a97fe91fa435ed9bdab4d497a87efe138/evidence/week-1/02-vpc.png) |
| 5 | Tạo Subnet | `config-project-subnet`, Available, CIDR `10.0.1.0/24`, AZ `us-east-1a`, không tự cấp IPv4 công khai | [03-subnet.png](https://github.com/quangtruong2006/aws-config-compliance-project/blob/cc59000a97fe91fa435ed9bdab4d497a87efe138/evidence/week-1/03-subnet.png) |
| 6 | Tạo Security Group | `config-test-sg` thuộc VPC dự án; 0 inbound và 1 outbound rule | [04-security-group.png](https://github.com/quangtruong2006/aws-config-compliance-project/blob/cc59000a97fe91fa435ed9bdab4d497a87efe138/evidence/week-1/04-security-group.png) |
| 7 | Tạo S3 Bucket kiểm thử | `config-test-24110367-01`; Block all public access bật | [05-s3-bucket.png](https://github.com/quangtruong2006/aws-config-compliance-project/blob/cc59000a97fe91fa435ed9bdab4d497a87efe138/evidence/week-1/05-s3-bucket.png) |
| 8 | Kiểm tra Tags tài nguyên | Bốn tài nguyên có Project, Owner, Environment; phát hiện giá trị Project của SG thiếu hai ký tự | [06-resource-tags.png](https://github.com/quangtruong2006/aws-config-compliance-project/blob/cc59000a97fe91fa435ed9bdab4d497a87efe138/evidence/week-1/06-resource-tags.png) |
| 9 | Kiểm tra IAM LabRole | AWS CLI trả về ConfigTrusted = False | [07-labrole.png](https://github.com/quangtruong2006/aws-config-compliance-project/blob/cc59000a97fe91fa435ed9bdab4d497a87efe138/evidence/week-1/07-labrole.png) |
| 10 | Gỡ bỏ thiết lập AWS Config chưa được duyệt | Recorder và Delivery Channel rỗng tại us-east-1; role AWSServiceRoleForConfig không tồn tại | [08-aws-config-cleanup.png](https://github.com/quangtruong2006/aws-config-compliance-project/blob/cc59000a97fe91fa435ed9bdab4d497a87efe138/evidence/week-1/08-aws-config-cleanup.png) |
| 11 | Quản lý phiên bản và lưu minh chứng | Repository có README, 1 file Draw.io và 8 ảnh minh chứng | [Commit lưu tài liệu tuần 1](https://github.com/quangtruong2006/aws-config-compliance-project/commit/cc59000a97fe91fa435ed9bdab4d497a87efe138) |

### 3.1. Thông số cơ sở hạ tầng

| Thành phần | Tên và định danh | Cấu hình xác minh được |
|---|---|---|
| VPC | `config-project-vpc` / `vpc-0e3eb4c49ac567929` | `10.0.0.0/16`, Available, DNS resolution bật, DNS hostnames tắt |
| Subnet | `config-project-subnet` / `subnet-0a858bf48350353b1` | `10.0.1.0/24`, `us-east-1a`, thuộc VPC dự án |
| Security Group | `config-test-sg` / `sg-06c721535f8497074` | 0 inbound, 1 outbound |
| S3 | `config-test-24110367-01` | Block all public access bật |
| IAM | `LabRole` | Role có sẵn của Lab; kiểm tra service principal AWS Config cho kết quả False |

VPC tạo phạm vi mạng riêng của dự án. Subnet chia dải mạng trong VPC để chuẩn bị cho các tài nguyên thử nghiệm EC2. Security Group kiểm soát lưu lượng vào và ra của tài nguyên được gắn với nó, đồng thời tạo cơ sở cho bài kiểm tra SSH. S3 Bucket là đối tượng thử nghiệm các quy tắc liên quan đến quyền truy cập công khai. Bucket thử nghiệm khác với Delivery Bucket dùng để lưu dữ liệu AWS Config.

### 3.2. Kiểm tra Tags

Theo ảnh CloudShell lúc 14:18:15 ngày 11/12/2026 (UTC+7):

| Tài nguyên | Project | Owner | Environment |
|---|---|---|---|
| VPC | AWS-Config-Compliance | 24110367 | Lab |
| Subnet | AWS-Config-Compliance | 24110367 | Lab |
| Security Group | AWS-Config-Complian | 24110367 | Lab |
| S3 Bucket | AWS-Config-Compliance | 24110367 | Lab |

Các thẻ Owner và Environment nhất quán. Security Group cần sửa Project thành `AWS-Config-Compliance` và chụp lại kết quả. Chưa có minh chứng sửa lỗi này, do đó không ghi nhận là đã hoàn thành.

Minh chứng: [Kết quả kiểm tra Tags](https://github.com/quangtruong2006/aws-config-compliance-project/blob/cc59000a97fe91fa435ed9bdab4d497a87efe138/evidence/week-1/06-resource-tags.png).

## 4. Thiết kế kiến trúc dự kiến

Sơ đồ hiện có chia hệ thống thành ba nhóm: tài nguyên kiểm thử; ghi nhận và đánh giá; quyền, lưu trữ và xử lý.

- Tài nguyên kiểm thử gồm S3 Bucket, Security Group và EBS Volume. VPC và Subnet là hạ tầng mạng phục vụ tài nguyên EC2 dự kiến.
- AWS Config Configuration Recorder dự kiến ghi nhận ba loại tài nguyên `AWS::S3::Bucket`, `AWS::EC2::SecurityGroup`, `AWS::EC2::Volume`. Giới hạn phạm vi ghi nhận giúp tránh thu thập nhiều loại tài nguyên không cần thiết.
- Managed Rules kiểm tra những yêu cầu bảo mật có sẵn của AWS. Lambda Custom Rule dự kiến dùng Python kiểm tra Tags Project và Owner của Security Group và gửi kết quả đánh giá qua PutEvaluations.
- AWS Config tổng hợp kết quả COMPLIANT hoặc NON_COMPLIANT. Với quy tắc được chọn và quyền phù hợp, Systems Manager Automation dự kiến thực hiện khắc phục. CloudWatch hỗ trợ theo dõi log và lỗi Lambda. S3 Delivery Bucket dùng lưu lịch sử cấu hình.

Đây là kiến trúc mục tiêu, không phải sơ đồ hệ thống đã chạy hoàn chỉnh. AWS Config, các Rules, EC2/EBS thử nghiệm, Lambda, CloudWatch và SSM Automation chưa có minh chứng vận hành trong tuần 1. Sơ đồ được AI hỗ trợ tạo; sinh viên cần tự giải thích, kiểm tra và chỉnh sửa khi có thay đổi thực tế.

Minh chứng: [Sơ đồ Draw.io tại commit tuần 1](https://github.com/quangtruong2006/aws-config-compliance-project/blob/cc59000a97fe91fa435ed9bdab4d497a87efe138/architecture/AWS-Config-Architecture.drawio).

## 5. Vấn đề phát sinh và cách xử lý

### 5.1. Quyền IAM để vận hành AWS Config

Trong quá trình chuẩn bị AWS Config, role có sẵn LabRole không chứa `config.amazonaws.com` trong danh sách dịch vụ tin cậy đã kiểm tra. Kết quả tại 14:20:16 ngày 11/12/2026 (UTC+7) hiển thị `ConfigTrusted: False`.

Một lần thiết lập AWS Config đã sử dụng Service-linked Role. Sau khi giảng viên không chấp thuận cách này, sinh viên thực hiện gỡ Configuration Recorder, Delivery Channel và role `AWSServiceRoleForConfig`. Việc kiểm tra sau gỡ bỏ cho kết quả vào lúc 14:21:23 ngày 11/12/2026 (UTC+7):

```json
{"ConfigurationRecorders": []}
```

```json
{"DeliveryChannels": []}
```

Lệnh `aws iam get-role --role-name AWSServiceRoleForConfig --no-cli-pager` trả về lỗi `NoSuchEntity`. Trong trường hợp này, kết quả xác nhận role không còn tồn tại. Hai danh sách rỗng xác nhận không còn recorder và delivery channel tại Region us-east-1 được kiểm tra.

AWS Config chưa được vận hành theo một phương án IAM được giảng viên duyệt. Không tiếp tục tạo role hoặc bật lại recorder bằng phương án không được chấp thuận. Trạng thái xóa S3 Delivery Bucket cũ chưa được xác nhận.

Minh chứng: [Kiểm tra LabRole](https://github.com/quangtruong2006/aws-config-compliance-project/blob/cc59000a97fe91fa435ed9bdab4d497a87efe138/evidence/week-1/07-labrole.png); [Kiểm tra dọn dẹp AWS Config](https://github.com/quangtruong2006/aws-config-compliance-project/blob/cc59000a97fe91fa435ed9bdab4d497a87efe138/evidence/week-1/08-aws-config-cleanup.png).

### 5.2. Git và quản lý minh chứng

Thư mục project ban đầu chưa có Git nên lệnh `git status` báo `not a git repository`. Sinh viên đã khởi tạo Git, liên kết remote origin, fetch và đồng bộ nhánh main với origin/main trước khi thêm, commit và push sơ đồ cùng ảnh. Cảnh báo LF/CRLF của file Draw.io là cảnh báo về ký tự xuống dòng, không phải lỗi chặn commit.

Commit tài liệu hiện có: [cc59000a97fe91fa435ed9bdab4d497a87efe138](https://github.com/quangtruong2006/aws-config-compliance-project/commit/cc59000a97fe91fa435ed9bdab4d497a87efe138). Commit message thực tế: `Complete week 1 architecture and AWS infrastructure evidence`. Các commit sau cần sử dụng quy ước `feat:`, `fix:`, `docs:`, `test:` hoặc `chore:` phù hợp.

## 6. Đánh giá tiến độ, chi phí và công việc tiếp theo

### 6.1. Tiến độ tuần 1

Đã có minh chứng cho việc khởi động Lab, tạo VPC, Subnet, Security Group và S3 Bucket, kiểm tra Tags, kiểm tra IAM, dọn dẹp thiết lập AWS Config chưa được chấp thuận, lập sơ đồ kiến trúc với hỗ trợ của AI và lưu tài liệu lên GitHub.

Chưa hoàn thành việc vận hành AWS Config bằng quyền được duyệt, triển khai tối thiểu 6 Managed Rules, 1 Lambda Custom Rule, kiểm thử các trạng thái tuân thủ, khắc phục tự động và báo cáo tuân thủ thực tế. Cần sửa Tag Project của Security Group. Các ảnh console 01–05 chưa hiển thị đồng thời đầy đủ Account ID, Region và thời gian tuyệt đối; ảnh CLI 06–08 có thông tin này. Sinh viên cần bổ sung minh chứng thời gian cho ảnh console nếu giảng viên yêu cầu từng ảnh đầy đủ các trường.

### 6.2. Chi phí và quản lý tài nguyên

Ảnh Learner Lab hiển thị Used $0 of $50 ở thời điểm chụp; đây không phải hóa đơn cuối cùng hoặc bằng chứng chi phí toàn dự án bằng 0. Phạm vi recorder trong thiết kế được giới hạn ở ba loại tài nguyên. Chưa có bằng chứng xác nhận đã End Lab, xóa Delivery Bucket cũ hoặc hoàn tất việc dọn dẹp tài nguyên cuối phiên. Cần kiểm tra tài nguyên và ngân sách, thực hiện dừng/xóa theo quy định môn học trước khi kết thúc phiên.

Minh chứng: [Ảnh Learner Lab](https://github.com/quangtruong2006/aws-config-compliance-project/blob/cc59000a97fe91fa435ed9bdab4d497a87efe138/evidence/week-1/01-learner-lab.png).

### 6.3. Kế hoạch tuần 2

1. Trao đổi với giảng viên về phương án IAM hợp lệ cho AWS Config; chỉ triển khai khi phương án được chấp thuận.
2. Sửa Tag Project của Security Group, kiểm tra lại các tài nguyên nền tảng và Delivery Bucket cũ.
3. Thiết lập Configuration Recorder và Delivery Channel theo quyền được duyệt; xác nhận trạng thái ghi nhận.
4. Triển khai ít nhất 6 Managed Rules và 1 Lambda Custom Rule theo phạm vi đề tài.
5. Tạo các trường hợp kiểm thử có kiểm soát, ghi nhận kết quả COMPLIANT/NON_COMPLIANT và khôi phục cấu hình an toàn sau kiểm thử.
6. Lưu mã nguồn, cấu hình và ảnh minh chứng theo từng chức năng; sử dụng commit message chuẩn và link file/commit cụ thể.

Các đầu việc về recorder và rules phụ thuộc việc giải quyết IAM. Không ghi nhận kết quả trước khi có kiểm thử thực tế.

## 7. Khai báo sử dụng AI
### 7.1. Công cụ và model

- Có sử dụng LLM/AI: **Có**.
- Công cụ: ChatGPT.
- Model của cuộc trò chuyện tạo bản tham khảo này: GPT-6.2.
- Mục đích: giải thích kiến thức, hướng dẫn triển khai AWS, thiết kế sơ đồ, tham khảo AWS CLI, xử lý lỗi IAM và Git, hướng dẫn thu thập minh chứng, rà soát dữ liệu và soạn bản nháp báo cáo.

### 7.2. Prompt thực tế có trong lịch sử cuộc trò chuyện

Tổng hợp nội dung các prompt đã sử dụng:
- Giải thích nguyên lý hoạt động của AWS Config và các dịch vụ liên quan.
- Hướng dẫn xây dựng kiến trúc hệ thống đánh giá tuân thủ cấu hình AWS.
- Hướng dẫn cấu hình VPC, Subnet, Security Group và S3 Bucket.
- Phân tích Trust Policy của IAM LabRole.
- Hướng dẫn xử lý vấn đề quyền AWS Config và gỡ Service-linked Role.
- Hướng dẫn sử dụng AWS CLI để kiểm tra tài nguyên và Tags.
- Hướng dẫn sử dụng Git, GitHub và xử lý lỗi khi push tài liệu.
- Hỗ trợ xây dựng bản nháp báo cáo và kiểm tra minh chứng GitHub.

### 7.3. Nội dung AI tạo, phần sinh viên thực hiện và commit minh chứng

| Nội dung | Phần AI hỗ trợ/tạo | Phần sinh viên thực hiện có căn cứ | Link minh chứng |
Giải thích kiến thức về các dịch vụ AWS, đề xuất kiến trúc hệ thống, tạo sơ đồ Draw.io, cung cấp các lệnh AWS CLI để kiểm tra cấu hình và xử lý vấn đề IAM, hướng dẫn sử dụng Git, phân tích lỗi trong quá trình triển khai, hỗ trợ tạo bản nháp báo cáo và tổng hợp link minh chứng.

### 7.4. Phần sinh viên tự chỉnh sửa và xác nhận

Trực tiếp triển khai VPC, Subnet, Security Group và S3 Bucket trên AWS Learner Lab. Điều chỉnh thông số tài nguyên phù hợp với môi trường thực hành, kiểm tra quyền IAM, thực hiện gỡ cấu hình AWS Config theo yêu cầu của giảng viên, chạy các lệnh kiểm tra bằng AWS CLI, thu thập ảnh minh chứng thực tế và đưa tài liệu lên GitHub bằng CMD.

## 8. Danh sách cần xác nhận trước khi nộp

- [ ] Điền số giờ thực tế và tự trình bày những điều đã hiểu được.
- [ ] Tự viết báo cáo chính thức theo tiêu chí GVHD, khai báo trung thực việc AI đã tạo bản tham khảo.
- [ ] Bổ sung prompt thực tế còn thiếu và phần sinh viên trực tiếp chỉnh sửa kèm commit.
- [ ] Sửa Tag Project của Security Group và bổ sung ảnh/commit mới nếu đã thực hiện.
- [ ] Kiểm tra minh chứng thời gian, trạng thái Delivery Bucket, chi phí và việc kết thúc Lab.
- [ ] Xác nhận giảng viên có quyền xem repository và các permalink.
- [ ] Lưu báo cáo chính thức tại `reports/week-1.md`, commit với tiền tố `docs:`, push và lấy link commit thực tế.

---

Nguồn dữ liệu: README, file Draw.io và toàn bộ 8 ảnh minh chứng tại các permalink GitHub nêu trên; kết quả lệnh và thông tin triển khai sinh viên cung cấp trong cuộc trò chuyện. Không có xác nhận số giờ, commit báo cáo tự viết, trạng thái sửa Tag SG hay dọn dẹp Delivery Bucket. Không suy diễn các kết quả chưa thực hiện thành kết quả thành công.
