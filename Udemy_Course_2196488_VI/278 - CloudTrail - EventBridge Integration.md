# Bài 278 – Tích hợp CloudTrail với EventBridge

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Một tích hợp **rất quan trọng** cần biết: CloudTrail với **Amazon EventBridge** để **chặn bắt bất kỳ API call nào**.

**Ví dụ:** muốn nhận **thông báo SNS** mỗi khi người dùng **xóa bảng DynamoDB** bằng API **DeleteTable**.
- Mọi API call trên AWS đều được **ghi vào CloudTrail**.
- Mọi API call này **cũng trở thành sự kiện trong EventBridge**.
- Tìm đúng API call **DeleteTable** và **tạo rule**; rule có đích là **Amazon SNS** → tạo cảnh báo.

**Thêm ví dụ:**
- Thông báo khi người dùng **assume một role**: **AssumeRole** là API của IAM (thực tế là STS) → ghi vào CloudTrail → EventBridge kích hoạt message vào **SNS topic**.
- Chặn bắt API **thay đổi inbound rule của Security Group**: **AuthorizeSecurityGroupIngress** (API của EC2) → CloudTrail → EventBridge → thông báo **SNS**.

Khả năng là vô tận.

---

## 2. Phân tích & tóm tắt kiến thức

### Luồng
```text
User / App ──API call──► AWS service ──log──► CloudTrail ──event──► EventBridge rule ──► SNS / Lambda / ...
```

### Ví dụ rule

| API cần bắt | Dịch vụ | Use case |
|---|---|---|
| `DeleteTable` | DynamoDB | Cảnh báo xóa bảng |
| `AssumeRole` | STS / IAM | Theo dõi việc assume role |
| `AuthorizeSecurityGroupIngress` | EC2 | Cảnh báo mở port SG |
| `ConsoleLogin` (root) | Sign-in | Cảnh báo root đăng nhập |

### Event pattern mẫu
```json
{
  "source": ["aws.dynamodb"],
  "detail-type": ["AWS API Call via CloudTrail"],
  "detail": { "eventSource": ["dynamodb.amazonaws.com"], "eventName": ["DeleteTable"] }
}
```

### 💡 Mẹo thi SAA
- **"Nhận thông báo / tự động phản ứng ngay khi có một API call cụ thể"** → **CloudTrail + EventBridge rule (AWS API Call via CloudTrail) → SNS/Lambda**.
