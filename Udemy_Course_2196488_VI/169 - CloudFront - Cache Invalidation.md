# Bài 169 – CloudFront: Cache Invalidation

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

CloudFront có **backend origin**. Khi bạn **cập nhật origin**, các **edge location không biết**, và chỉ lấy nội dung mới **sau khi TTL của cache hết hạn**.

Điều đó có thể không mong muốn – bạn muốn nội dung mới được phục vụ **càng sớm càng tốt** → **ép làm mới cache** toàn bộ hoặc một phần, **bỏ qua TTL** → thực hiện **CloudFront Invalidation**.
- Truyền **đường dẫn file**: vô hiệu hóa **toàn bộ** bằng `*`, hoặc **một đường dẫn cụ thể**, vd. `/images/*`.

### Ví dụ
- Distribution có 2 edge location, mỗi cái có **cache riêng** chứa `index.html` và các ảnh lấy từ origin **S3 bucket**. **TTL = 1 ngày** → sau một ngày edge mới tải lại.
- Admin **cập nhật file** trong bucket: thêm/sửa ảnh, sửa `index.html`, muốn user thấy **ngay**.
- Thực hiện invalidation 2 đường dẫn:
  - `/index.html` – vô hiệu hóa một file cụ thể.
  - `/images/*` – xóa mọi ảnh khỏi cache.
- CloudFront yêu cầu các edge location **xóa** các file đó khỏi cache.
- Lần tới user yêu cầu `index.html` → edge thấy **không còn trong cache** → **lấy bản mới** từ origin.

---

## 2. Tóm tắt kiến thức

| Khái niệm | Chi tiết |
|---|---|
| Vấn đề | Origin đổi nhưng edge vẫn phục vụ bản cũ tới khi **TTL hết hạn** |
| Giải pháp | **Invalidation** – xóa object khỏi cache edge |
| Đường dẫn | `/*` (toàn bộ), `/index.html`, `/images/*` |
| Sau invalidation | Request tiếp theo → edge lấy **bản mới** từ origin |

### Mẹo thi SAA
- "Đã cập nhật file trên S3 nhưng user vẫn thấy bản cũ qua CloudFront" → **Create Invalidation** (hoặc chờ TTL / dùng tên file có version).
- Invalidation có **chi phí** khi vượt hạn mức miễn phí → thực tế nên dùng **versioned file names** (vd. `app.v2.js`).
