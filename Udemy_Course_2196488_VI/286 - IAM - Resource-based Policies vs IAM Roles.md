# Bài 286 – IAM: Resource-based Policy vs IAM Role

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Xem khác biệt căn bản giữa **IAM role** và **resource-based policy**.

### Hai cách truy cập cross-account
Khi muốn gọi API trên một S3 bucket ở account khác, có hai lựa chọn:
1. **Assume role**: user ở Account A **assume một role** ở Account B, role này có quyền truy cập S3 bucket.
2. **Resource-based policy**: đặt **bucket policy** trên S3 bucket ở Account B, cho phép user ở Account A truy cập.

Cả hai đều hợp lệ, nhưng có khác biệt:
- Khi **assume role**, bạn **từ bỏ toàn bộ quyền gốc** và nhận **mọi quyền gán cho role**. Rất quan trọng: không dùng được quyền gốc nữa.
- Khi dùng **resource-based policy**, principal **không assume role**, nên **không phải từ bỏ quyền** của mình.

**Ví dụ:** user ở Account A cần **scan bảng DynamoDB ở Account A** và **ghi vào S3 bucket ở Account B** → nên dùng **resource-based policy**: không phải assume role, vừa scan được DynamoDB vừa ghi được vào S3 ở account kia.

Resource-based policy được ngày càng nhiều dịch vụ hỗ trợ: **S3 bucket, SNS topic, SQS queue, Lambda function**…

### Trường hợp EventBridge
Khi một **EventBridge rule** chạy, nó cần **quyền trên target**:
- Nếu target **hỗ trợ resource-based policy** – **Lambda, SNS, SQS, S3, API Gateway** – EventBridge có thể **thêm resource-based policy vào target** để cho phép rule gọi.
- Nếu target **không** (hoặc EventBridge chưa hỗ trợ) – **Kinesis Data Streams, EC2 Auto Scaling, Systems Manager Run Command, ECS task** – EventBridge dùng **IAM role** để gọi.
- Lưu ý: **Kinesis Data Streams** có hỗ trợ resource-based policy, nhưng **EventBridge vẫn dùng IAM role**.

Muốn biết chắc thì xem cấu hình của rule. Với đề thi, chỉ cần nhớ: **Lambda, SNS, SQS, S3 → resource-based policy**; **Kinesis, EC2 Auto Scaling… → IAM role**.

---

## 2. Phân tích & tóm tắt kiến thức

### So sánh

| | **Assume IAM Role** | **Resource-based Policy** |
|---|---|---|
| Cơ chế | STS AssumeRole → credential tạm của role | Tài nguyên cho phép principal ngoài account |
| Quyền gốc | ❌ **Mất** trong phiên role | ✅ **Giữ nguyên** |
| Phù hợp | Truy cập nhiều tài nguyên ở account kia | **Vừa dùng tài nguyên account mình vừa account kia** |
| Hỗ trợ | Mọi dịch vụ | S3, SNS, SQS, Lambda, KMS, ECR, API Gateway… |

### Ví dụ DynamoDB → S3 cross-account
```text
User (Account A) ──scan──► DynamoDB (Account A)
                 ──put───► S3 bucket (Account B)  ← bucket policy cho phép user A
(Nếu assume role ở B → mất quyền scan DynamoDB ở A)
```

### EventBridge gọi target bằng gì

| Target | Cơ chế |
|---|---|
| **Lambda, SNS, SQS, S3, API Gateway** | **Resource-based policy** |
| **Kinesis Data Streams, EC2 Auto Scaling, SSM Run Command, ECS task** | **IAM role** |

### 💡 Mẹo thi SAA
- **"Cần giữ quyền ở account gốc trong khi truy cập tài nguyên account khác"** → **resource-based policy**.
- EventBridge → Lambda/SNS/SQS: kiểm tra **resource-based policy** của target; EventBridge → Kinesis/ECS: kiểm tra **IAM role** của rule.
