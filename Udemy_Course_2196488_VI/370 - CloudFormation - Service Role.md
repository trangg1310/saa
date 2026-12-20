# Bài 370 – CloudFormation Service Role

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Một điều cần biết về CloudFormation và bảo mật: CloudFormation dùng được **service role**.

### Service role là gì
- Là **IAM role** bạn tạo, **dành riêng cho CloudFormation**, cho phép CloudFormation **tạo, cập nhật, xóa tài nguyên của stack thay mặt bạn**.
- Muốn cho user khả năng tạo/cập nhật/xóa tài nguyên stack nhưng user **không có quyền làm việc trực tiếp** với tài nguyên → dùng service role.

### Ví dụ
- Quyền IAM của user: thao tác trên **CloudFormation** + **`iam:PassRole`**.
- Tạo **service role** cho CloudFormation có quyền **`s3:*`** trên bucket (tạo, cập nhật, xóa bucket).
- CloudFormation tạo được S3 bucket **nhờ service role**, vì user đã **chuyển (pass) role** đó cho CloudFormation.

### Use case bảo mật
Đạt **nguyên tắc least privilege**: không cho user mọi quyền tạo tài nguyên, chỉ cho quyền **dùng service role** trên CloudFormation. Để hoạt động, user **phải có quyền `iam:PassRole`** – quyền cần thiết để **gán một role cho một dịch vụ** AWS.

### Demo
- **IAM → Roles → Create role** → AWS service → **CloudFormation** → policy **AmazonS3FullAccess** → tên **DemoRoleForCFNWithS3Capabilities**. Role này cho CloudFormation làm mọi thứ với S3.
- **CloudFormation → Create stack** (template có sẵn), tên DemoRole → Next → mục **Permissions** có **IAM role** (tùy chọn):
  - Không chọn → CloudFormation dùng **quyền cá nhân của bạn**;
  - Chọn **DemoRoleForCFNWithS3Capabilities** → role dùng cho **mọi thao tác của stack**, không dùng quyền cá nhân nữa.
- Vì role chỉ có quyền S3 mà template tạo **EC2** → stack sẽ **thất bại**. Nhưng đây là nơi định nghĩa quyền khi dùng IAM role cho CloudFormation.

---

## 2. Phân tích & tóm tắt kiến thức

### Luồng
```text
User (quyền: cloudformation:* + iam:PassRole)
   │  CreateStack(RoleARN = CFNServiceRole)
   ▼
CloudFormation ──assume──► CFNServiceRole (quyền: s3:*) ──► tạo/sửa/xóa S3 bucket
(User không có quyền s3 trực tiếp)
```

### Policy cho user
```json
{
  "Version": "2012-10-17",
  "Statement": [
    { "Effect": "Allow", "Action": "cloudformation:*", "Resource": "*" },
    { "Effect": "Allow", "Action": "iam:PassRole",
      "Resource": "arn:aws:iam::123456789012:role/DemoRoleForCFNWithS3Capabilities" }
  ]
}
```

### 💡 Mẹo thi SAA
- **"User tạo stack nhưng không có quyền trực tiếp với tài nguyên, least privilege"** → **CloudFormation service role** + **`iam:PassRole`**.
- `iam:PassRole` cũng cần khi gán role cho **EC2, Lambda, ECS task**…
