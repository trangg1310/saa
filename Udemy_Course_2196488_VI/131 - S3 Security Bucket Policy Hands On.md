# Bài 131 – Thực hành S3 Bucket Policy

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Mục tiêu: tạo bucket policy để truy cập `coffee.jpg` bằng **public URL**.

### Bước 1 – Cho phép public access ở cấp bucket
Tab **Permissions** → **Block public access (bucket settings)** → **Edit** → **bỏ tick** → cho phép public access → xác nhận.

⚠️ Đây là **hành động nguy hiểm** – chỉ làm khi **chắc chắn** muốn đặt bucket policy public. Nếu đặt dữ liệu thật của công ty lên bucket rồi để public → **rò rỉ dữ liệu**.

**Permissions overview**: "Objects can be public".

### Bước 2 – Tạo bucket policy
Kéo xuống **Bucket policy** (hiện chưa có) → muốn làm **toàn bộ bucket public**.
- Có thể xem **Policy examples** (tài liệu với nhiều use case và policy tương ứng).
- Ta dùng **AWS Policy Generator**:
  - Type: **S3 Bucket Policy**.
  - Effect: **Allow**.
  - Principal: **`*`** (bất kỳ ai).
  - Actions: **GetObject** (đọc object).
  - **ARN**: copy **Bucket ARN** từ S3 (vd. `arn:aws:s3:::stephane-demo-s3-v12`), dán vào, **thêm `/*`** ở cuối. Lý do: action `GetObject` áp dụng cho **object trong bucket**, mà object nằm sau dấu `/`, `*` đại diện cho mọi object.
  - **Add Statement** → **Generate Policy** → copy JSON.
- Dán vào **Bucket policy** → Save changes (nếu lỗi do có dấu cách thừa thì xóa đi) → áp dụng thành công.

### Kiểm tra
Vào `coffee.jpg` → copy **Object URL** → mở → ảnh **hiển thị đầy đủ** – object giờ **public**, cũng như mọi object khác trong bucket.

---

## 2. Tóm tắt

### Policy tạo ra
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": "*",
    "Action": "s3:GetObject",
    "Resource": "arn:aws:s3:::stephane-demo-s3-v12/*"
  }]
}
```

| Bước | Thao tác |
|---|---|
| 1 | Tắt **Block Public Access** (bucket level) |
| 2 | **Policy Generator**: Allow, `*`, `s3:GetObject`, `arn:...:bucket/*` |
| 3 | Dán vào **Bucket policy** → Save |
| 4 | Object URL → truy cập được |

### Lưu ý
- Resource phải có **`/*`** cho action cấp object (`GetObject`, `PutObject`); action cấp bucket (`ListBucket`) dùng ARN **không** có `/*`.
- Phải tắt Block Public Access trước, nếu không sẽ không lưu được policy public.
