# Bài 174 – Kiến trúc: Snowball vào Glacier

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tình huống có thể ra thi: muốn **Snowball import dữ liệu trực tiếp vào Glacier**.

- **Snowball không thể import trực tiếp vào Glacier**.
- Giải pháp: import vào **Amazon S3 trước**, rồi tạo **S3 lifecycle policy** để **chuyển object sang Glacier**.

Đơn giản: Snowball import vào **S3** → nhờ **lifecycle policy**, dữ liệu được chuyển sang **Glacier**. Cần nhớ cho kỳ thi.

---

## 2. Tóm tắt

```
Snowball ──import──> Amazon S3 ──(S3 Lifecycle Policy)──> S3 Glacier
```

### Mẹo thi SAA
- "Snowball → Glacier trực tiếp?" → **Không được**. Phải **S3 + Lifecycle rule** (có thể đặt transition **0 ngày**).
