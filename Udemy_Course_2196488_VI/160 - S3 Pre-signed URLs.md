# Bài 160 – S3 Pre-signed URLs

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Pre-signed URL** là URL tạo bằng **S3 Console, CLI hoặc SDK**, có **thời hạn hết hạn**:
- **Console**: tối đa **12 giờ**.
- **CLI**: tối đa **168 giờ** (7 ngày).

Người nhận URL **kế thừa quyền của user đã tạo URL** cho thao tác **GET** hoặc **PUT**.

### Use case
- Bucket **private**, muốn cho **người ngoài AWS** truy cập **một file**, nhưng **không muốn làm file public** hay phá vỡ bảo mật.
- Chủ bucket/user tạo **pre-signed URL** cho file → S3 trả về URL **đã được ký**, mang **credentials** (quyền truy cập file) của bạn.
- Gửi URL cho người cần, truy cập trong **thời gian giới hạn** → họ dùng URL để **tải file** từ bucket.

Pre-signed URL rất phổ biến để cấp **truy cập tạm thời** cho **một file cụ thể** – **download hoặc upload**.

**Ví dụ:**
- Chỉ cho **user đã đăng nhập** tải **video premium** từ bucket.
- Cho **danh sách user thay đổi liên tục** tải file bằng cách **tạo URL động**.
- Cho phép **tạm thời** một user **upload file** vào **vị trí chính xác** trong bucket, mà **bucket vẫn private**.

---

## 2. Tóm tắt kiến thức

| Đặc điểm | Chi tiết |
|---|---|
| Tạo bằng | Console, CLI, SDK |
| Hết hạn | Console **≤ 12h**, CLI/SDK **≤ 168h (7 ngày)** |
| Quyền | **Kế thừa quyền của người tạo** |
| Thao tác | **GET** (download) / **PUT** (upload) |
| Bucket | Vẫn **private** |

### Mẹo thi SAA
- "Cho người ngoài tải/upload **một file** tạm thời mà **không làm bucket public**" → **Pre-signed URL**.
- "Nội dung premium chỉ cho user đã đăng nhập" → ứng dụng **tạo pre-signed URL** sau khi xác thực.
- Người tạo URL **mất quyền** → URL cũng **không còn tác dụng**.
