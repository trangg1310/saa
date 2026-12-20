# Bài 129 – Thực hành S3

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Tạo bucket
Vào **Amazon S3** → **Create bucket**:
- **Region**: bucket được tạo ở một Region cụ thể, vd. **Europe (Ireland) eu-west-1** (đổi ở góc trên phải).
- **Bucket type**:
  - **General purpose** – phổ biến và được khuyến nghị cho hầu hết kiểu truy cập → dùng cái này.
  - **Directory** – cho use case **độ trễ thấp** (không dùng).
- **Namespace**: trước chỉ có **Global**, giờ có **Global** và **Account Regional namespace**:
  - **Global**: đặt tên `test` → Create → lỗi "**bucket với tên này đã tồn tại**" (ai đó đã dùng). Phải đảm bảo tên **duy nhất toàn cầu**, vd. `stephane-demo-s3-v6`… nếu bị trùng thì tăng số tiếp.
  - **Account Regional namespace**: đặt tên gì cũng được (`test`, `demo`…), AWS **thêm hậu tố** gồm **số tài khoản** và **Region** → **đảm bảo khả dụng**. Đây là cách **được khuyến nghị** từ nay – dùng cùng tên `demo` ở mọi Region, mọi tài khoản.
  - Trong demo, giảng viên đặt `stephane-demo-s3-v12` (Global, còn trống).
- **Object Ownership**: **ACLs disabled** (khuyến nghị, thiết lập bảo mật) – để mặc định.
- **Block Public Access**: **để bật** – chặn mọi truy cập public, bảo mật tối đa, chỉ ta upload được.
- **Bucket Versioning**: **tắt** (sẽ bật ở bài sau).
- Tags: không cần.
- **Default encryption**: **SSE-S3** (server-side encryption với key do Amazon S3 quản lý) – mọi object được mã hóa (học sau). **Bucket Key: Enable**.
→ **Create bucket**.

Danh sách **General purpose buckets** hiển thị bucket của **mọi Region** (Ireland, London, us-east-1, Frankfurt…). Có thể tìm kiếm.

### Upload object
Vào bucket → **Upload** → **Add files** → chọn `coffee.jpg` trong thư mục code s3 (image/jpeg, ~100 KB), đích `s3://stephane-demo-…` → Upload.

Bấm vào object → xem **Properties**: nơi upload, kích thước, loại, **Object URL**…

### Mở object – hai loại URL
- Bấm **Open** → **xem được** ảnh `coffee.jpg`.
- Copy **Object URL** (public URL) → dán vào trình duyệt → **AccessDenied**.
- Khác biệt: URL khi bấm Open có phần đầu giống, nhưng phía sau **rất dài và phức tạp** – đó là **S3 pre-signed URL**: chứa **chữ ký (signature)** xác minh chính bạn là người gửi request, tức là có **credentials** của bạn được mã hóa trong URL → S3 thấy "Stephane được phép xem object của mình" → hiển thị.
- Public URL không chạy; pre-signed URL (chỉ cho bạn) thì chạy. Bài sau sẽ làm object public để public URL cũng chạy.

### Thư mục
- **Create folder** → tên `images` → Create.
- Vào `images` → upload `beach.jpg` → đích là thư mục `images` trong bucket.
- Trải nghiệm giống Google Drive / Dropbox.
- Xóa thư mục: chọn `images` → **Delete** (xóa mọi thứ bên trong) → gõ `permanently delete` → xóa.

---

## 2. Tóm tắt

| Thiết lập khi tạo bucket | Giá trị |
|---|---|
| Bucket type | **General purpose** (Directory: low-latency) |
| Namespace | Global (tên duy nhất toàn cầu) hoặc **Account Regional** (khuyến nghị) |
| Object Ownership | **ACLs disabled** |
| Block Public Access | **On** |
| Versioning | Off (bật sau) |
| Default encryption | **SSE-S3**, Bucket Key enabled |

### Hai loại URL
| URL | Hoạt động? | Lý do |
|---|---|---|
| **Object (public) URL** | ❌ AccessDenied | Bucket private |
| **Pre-signed URL** (nút Open) | ✅ | Chứa **chữ ký/credentials** của bạn |

### Ghi nhớ
- "Thư mục" trong S3 chỉ là **prefix** của key.
- Danh sách bucket hiển thị **mọi Region** dù bucket thuộc một Region.
