# Bài 133 – Thực hành S3 Static Website

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Trước tiên upload thêm **`beach.jpg`** vào bucket → bucket có 2 file.

### Bật Static website hosting
Tab **Properties** → kéo xuống cuối → **Static website hosting** → **Edit**:
- **Enable**, hosting type: **Host a static website**.
- **Index document**: `index.html` – trang chủ mặc định của website (phải upload file này).
- Có cảnh báo: muốn bật website endpoint, **mọi nội dung phải đọc được public** – đã làm ở bài trước.
- **Save**.

### Upload index.html
Tab **Objects** → **Upload** → **Add files** → `index.html` → Upload.

### Truy cập
**Properties** → cuối trang **Static website hosting** → có **Bucket website endpoint** → copy, mở → "**I love coffee. Hello world!**" kèm ảnh `coffee.jpg`.
- Chuột phải ảnh → mở tab mới → thấy **public URL** của `coffee.jpg`.
- Nếu đổi coffee thành beach, `beach.jpg` cũng hiển thị được.

→ Bucket đã bật **static website hosting**, và nhờ **bucket policy public**, mọi file đều xem được.

---

## 2. Tóm tắt

| Bước | Thao tác |
|---|---|
| 1 | Upload nội dung (ảnh, `index.html`) |
| 2 | Properties → **Static website hosting → Enable**, index document `index.html` (có thể thêm error document) |
| 3 | Đảm bảo **public read** (bucket policy – bài 131) |
| 4 | Truy cập **Bucket website endpoint** |

💡 Website endpoint chỉ hỗ trợ **HTTP**; cần HTTPS và tên miền riêng → **CloudFront + ACM + Route 53**.
