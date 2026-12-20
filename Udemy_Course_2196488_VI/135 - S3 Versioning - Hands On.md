# Bài 135 – Thực hành S3 Versioning

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Bật versioning
**Properties** → **Bucket Versioning** → **Edit** → **Enable**. Từ giờ mọi file ghi đè sẽ thêm version vào bucket.

### Cập nhật website
Website đang hiển thị "I love coffee". Sửa `index.html` thành "**I REALLY love coffee**", lưu, **upload lại** `index.html` → ghi đè thành công. Refresh website → "I REALLY love coffee".

### Xem version
Bật toggle **Show versions** → thấy **Version ID**:
- `beach.jpg`, `coffee.jpg` có version **null** – vì upload **trước khi bật versioning**.
- `index.html` có **2 version**: một version **null** (upload trước khi bật), một version **có Version ID** (vừa upload).
→ Cập nhật file tạo **Version ID mới**. Chỉ thấy khi bật toggle.

### Rollback bằng xóa version cụ thể
Muốn quay về "I love coffee":
- Bật **Show versions**, chọn **đúng version ID mới nhất** của `index.html` → **Delete**.
- Xóa một **version ID cụ thể** gọi là **permanent delete** – thao tác **phá hủy, không hoàn tác được**. Gõ `permanently delete` → Delete objects.
- Bucket trở về trạng thái trước; refresh website → "I love coffee".

### Xóa thông thường → Delete marker
Tắt **Show versions**, chọn `coffee.jpg` → **Delete**. Lần này **không xóa version** mà **thêm delete marker** – không thực sự xóa object. Chỉ cần gõ `delete` (không phải permanently delete).
- Nhìn bucket: `coffee.jpg` **có vẻ đã mất**.
- Bật **Show versions**: thấy **delete marker** (có version ID riêng) trên `coffee.jpg`, còn `coffee.jpg` trước đó **vẫn còn** trong bucket, chỉ bị delete marker "che" về mặt version.
- Refresh website (ép refresh **Cmd+Shift+R**) → **ảnh không hiển thị**; mở ảnh trực tiếp → **404 Not Found**.

### Khôi phục
Chọn **delete marker** → **xóa (permanently delete) delete marker** → **khôi phục** version trước của object. Refresh website → `coffee.jpg` **hiện lại**.

---

## 2. Tóm tắt

| Hành động | Kết quả |
|---|---|
| Upload lại cùng key | Tạo **version mới** |
| Delete **version ID cụ thể** (Show versions bật) | **Xóa vĩnh viễn** version đó → rollback |
| Delete object (Show versions tắt) | Thêm **delete marker** → object "biến mất", **404** |
| Delete **delete marker** | **Khôi phục** object |

### Ghi nhớ
- File upload trước khi bật versioning → version **null**.
- Delete marker là cơ chế **chống xóa nhầm**.
- Mỗi version **đều tính phí lưu trữ**.
