# Bài 312 – Amazon Macie

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Macie** – dịch vụ **bảo mật và quyền riêng tư dữ liệu** fully managed, dùng **machine learning** và **pattern matching** để **phát hiện và bảo vệ dữ liệu nhạy cảm** trên AWS.

Cụ thể, Macie **cảnh báo** về dữ liệu nhạy cảm như **thông tin định danh cá nhân – PII (Personally Identifiable Information)**.

Rất đơn giản: dữ liệu PII nằm trong **S3 bucket**, được **Macie phân tích**, Macie phát hiện dữ liệu nào được phân loại là PII, rồi **thông báo qua EventBridge**. Từ đó tích hợp với **SNS topic**, **Lambda**…

Macie dùng để **tìm dữ liệu nhạy cảm trong S3 bucket** – và **chỉ làm việc đó**. **Bật bằng một click**, chỉ cần chỉ định các S3 bucket muốn quét.

---

## 2. Phân tích & tóm tắt kiến thức

| Thuộc tính | Giá trị |
|---|---|
| Chức năng | **Phát hiện dữ liệu nhạy cảm (PII)** |
| Kỹ thuật | ML + pattern matching |
| Phạm vi | **Chỉ S3** |
| Đầu ra | Findings → **EventBridge** → SNS, Lambda |
| Bật | 1 click, chọn bucket |

### Luồng
```text
S3 buckets ─► Macie (ML, pattern matching) ─► PII findings ─► EventBridge ─► SNS / Lambda
```

### 💡 Mẹo thi SAA
- **"Tìm PII / dữ liệu nhạy cảm trong S3"** → **Macie**.
