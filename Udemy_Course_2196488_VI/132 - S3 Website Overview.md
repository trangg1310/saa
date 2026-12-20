# Bài 132 – Tổng quan S3 Static Website Hosting

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Amazon S3 có thể dùng để **host website tĩnh** và cho phép truy cập từ internet.

URL website tùy theo **AWS Region** tạo bucket, có hai dạng:
- `http://bucket-name.s3-website-aws-region.amazonaws.com`
- `http://bucket-name.s3-website.aws-region.amazonaws.com`

Hai dạng rất giống nhau, chỉ khác **dấu gạch ngang (`-`)** hay **dấu chấm (`.`)** trước Region – không cần nhớ.

**Cách hoạt động:** bucket chứa các file (HTML, ảnh…), ta **bật website hosting**, user truy cập bucket qua URL tương ứng.

⚠️ Sẽ **không chạy** nếu bucket **không cho phép đọc public** – lý do ta học **bucket policy** ở bài trước.

**Lỗi 403 Forbidden** sau khi bật website hosting → bucket **chưa public** → phải gắn **bucket policy cho phép public read**.

---

## 2. Tóm tắt kiến thức

| Điểm | Chi tiết |
|---|---|
| Loại website | **Tĩnh** (HTML, CSS, JS, ảnh) |
| Endpoint | `bucket.s3-website-<region>.amazonaws.com` hoặc `bucket.s3-website.<region>.amazonaws.com` |
| Giao thức | **HTTP** (muốn HTTPS → dùng **CloudFront**) |
| Điều kiện | Bucket **public read** (tắt Block Public Access + bucket policy) |
| Lỗi 403 | Bucket chưa public |

### Mẹo thi SAA
- "Website tĩnh, chi phí thấp, không cần server" → **S3 static website**.
- **403 Forbidden** → thiếu bucket policy public / còn Block Public Access.
- Route 53 **Alias** trỏ được tới **S3 website endpoint** (bài 107).
