# Kiến trúc kiểm thử tuần 3 tại us-east-1

```mermaid
flowchart TD
  S[S3 bucket thử] --> REC
  SG[Security Group thử] --> REC
  REC[Config Recorder · AWSServiceRoleForConfig] --> CH[Delivery Channel]
  CH --> DEST[(S3 lưu snapshot)]
  REC --> S3[4 managed rule S3]
  REC --> SSH[restricted-ssh]
  REC --> TAG[custom-required-project-tags]
  TAG --> L[Lambda · LabRole]
  L --> CW[CloudWatch Logs · 7 ngày]
  L -->|PutEvaluations| C[AWS Config]
  S3 --> C
  SSH --> C
  C -->|Versioning NON_COMPLIANT trên một ID| A[Config Remediation]
  A -->|BucketName từ RESOURCE_ID| M[SSM Automation · LabRole]
  M -->|AWS-ConfigureS3BucketVersioning v1| S
  REC -.-> E[encrypted-volumes · không còn volume thử]
```

Mũi tên về S3 thể hiện thao tác bật Versioning. AWS Config ghi nhận thay đổi đó trong lần đánh giá tiếp theo. Bucket giao snapshot tách biệt với bucket thử. Recorder vẫn bao gồm EBS Volume trong ba loại tài nguyên, dù ID thử từ tuần 2 không còn kết quả.

Ca thủ công gọi trực tiếp cùng runbook. Ca tự động chỉ thay đổi trạng thái của bucket rồi theo dõi Config và SSM. [Bảng kiểm thử](../tests/week-3-results.md) ghi kết quả từng ca và trạng thái sau khi kết thúc.
