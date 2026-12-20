# Bài 153 – S3 Default Encryption vs Bucket Policy

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

- Hiện nay **mọi bucket** mặc định có **default encryption SSE-S3**, tự động áp dụng cho **object mới** trong **bucket mới**.
- Có thể đổi default encryption sang loại khác, vd. **SSE-KMS**.
- Ngoài ra có thể **bắt buộc mã hóa** bằng **bucket policy** – **từ chối** mọi API call PUT object **không có header mã hóa đúng** (vd. SSE-KMS hoặc SSE-C).

Ví dụ bucket policy:
- Nếu **PutObject** mà **không có header mã hóa `aws:kms`** → **Deny**.
- Nếu upload mà **không có thuật toán customer-provided (SSE-C)** → **Deny**.

**Bucket policy luôn được đánh giá TRƯỚC default encryption settings.**

Tóm lại: default encryption **bật sẵn** với **SSE-S3**, có thể đổi; và có thể áp **bucket policy** để **bắt buộc** loại mã hóa mong muốn.

---

## 2. Tóm tắt kiến thức

### Policy bắt buộc SSE-KMS
```json
{
  "Effect": "Deny",
  "Principal": "*",
  "Action": "s3:PutObject",
  "Resource": "arn:aws:s3:::my-bucket/*",
  "Condition": {
    "StringNotEquals": { "s3:x-amz-server-side-encryption": "aws:kms" }
  }
}
```

### Policy bắt buộc SSE-C
```json
{
  "Effect": "Deny",
  "Principal": "*",
  "Action": "s3:PutObject",
  "Resource": "arn:aws:s3:::my-bucket/*",
  "Condition": {
    "Null": { "s3:x-amz-server-side-encryption-customer-algorithm": "true" }
  }
}
```

| Cơ chế | Vai trò |
|---|---|
| **Default encryption** | Tự mã hóa object mới (mặc định **SSE-S3**) |
| **Bucket policy** | **Bắt buộc/từ chối** request thiếu header mã hóa – **đánh giá trước** default encryption |

### Mẹo thi SAA
- "Đảm bảo mọi object upload phải dùng SSE-KMS" → **bucket policy Deny** nếu header ≠ `aws:kms` (hoặc đặt default encryption SSE-KMS).
