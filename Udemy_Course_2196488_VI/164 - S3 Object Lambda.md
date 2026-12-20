# Bài 164 – S3 Object Lambda

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Một use case khác của S3 Access Points: **S3 Object Lambda**.
- Muốn **sửa đổi object ngay trước khi** ứng dụng gọi lấy về.
- Thay vì **nhân bản bucket** để có nhiều phiên bản của mỗi object → dùng **S3 Object Lambda**.
- Cần **S3 Access Points** (vừa học).

### Cách hoạt động
Trong cloud có một S3 bucket:
- **Ứng dụng E-commerce** sở hữu dữ liệu → truy cập **trực tiếp** bucket, **put/get object gốc**.
- **Ứng dụng Analytics** chỉ được xem **object đã ẩn bớt (redacted)** – một số dữ liệu bị xóa:
  - Thay vì tạo bucket mới, tạo **S3 Access Point** trên bucket, nối với một **Lambda function**. (Lambda cho phép chạy đoạn code trên cloud rất dễ.)
  - Lambda **redact** object khi nó được lấy về.
  - Trên Lambda tạo **S3 Object Lambda Access Point** → ứng dụng analytics truy cập qua đây.
  - Luồng: Analytics → **Object Lambda Access Point** → **gọi Lambda** → Lambda **lấy dữ liệu từ bucket**, chạy code **redact** → analytics nhận **object đã redact** từ **chính bucket** mà e-commerce dùng.
- **Ứng dụng Marketing** muốn **object được làm giàu (enriched)** dựa trên **database khách hàng thân thiết (customer loyalty)**:
  - Thay vì tạo bucket mới với dữ liệu làm giàu, dùng **Lambda khác** – tra cứu database loyalty để **làm giàu dữ liệu**.
  - Tạo **Object Lambda Access Point** trên đó → marketing truy cập để nhận **object đã làm giàu**.

→ **Chỉ cần một S3 bucket**, nhưng tạo access point và Object Lambda để **biến đổi dữ liệu** tùy ý.

### Use cases
- **Redact PII** (thông tin nhận dạng cá nhân) cho analytics hoặc môi trường non-production.
- **Chuyển đổi định dạng**, vd. **XML → JSON**, hoặc biến đổi bất kỳ.
- **Resize và watermark ảnh** **on the fly**, với watermark **riêng cho user** yêu cầu object.

---

## 2. Tóm tắt kiến thức

```
E-commerce App ───────────────────────────────> S3 Bucket (object gốc)
Analytics App → Object Lambda AP → Lambda (redact) → S3 Access Point → S3 Bucket
Marketing App → Object Lambda AP → Lambda (enrich + loyalty DB) → S3 Access Point → S3 Bucket
```

| Thành phần | Vai trò |
|---|---|
| **S3 Access Point** | Truy cập bucket |
| **Lambda function** | Biến đổi object khi GET |
| **S3 Object Lambda Access Point** | Endpoint ứng dụng gọi tới |

### Mẹo thi SAA
- "Mỗi ứng dụng cần một **phiên bản khác** của cùng dữ liệu (ẩn PII, đổi định dạng, watermark) **mà không nhân bản bucket**" → **S3 Object Lambda**.
