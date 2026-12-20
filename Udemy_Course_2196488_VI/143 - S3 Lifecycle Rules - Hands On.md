# Bài 143 – Thực hành S3 Lifecycle Rules

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Bucket → **Management** → **Create lifecycle rule** → tên **DemoRule**, **apply to all objects in the bucket** → xác nhận.

### 5 loại rule action
1. **Move current versions** of objects between storage classes.
2. **Move noncurrent versions** of objects between storage classes.
3. **Expire current versions** of objects.
4. **Permanently delete noncurrent versions** of objects.
5. **Delete expired object delete markers or incomplete multipart uploads**.

### Cấu hình ví dụ
**Current versions** (version mới nhất, hiển thị cho user – trong bucket có versioning):
- Sang **Standard-IA** sau **30 ngày**.
- Sang **Intelligent-Tiering** sau **60 ngày**.
- Sang **Glacier Instant Retrieval** sau **90 ngày**.
- Sang **Glacier Flexible Retrieval** sau **180 ngày**.
- Sang **Glacier Deep Archive** sau **365 ngày**.
(Thêm bao nhiêu transition cũng được; cần tick xác nhận.)

**Noncurrent versions** (object đã bị "ghi đè" bởi version mới): chuyển **nhanh hơn**, vd. sang **Glacier Flexible Retrieval** sau **90 ngày** vì sau đó không cần truy xuất. Có thể thêm transition.

**Expire current versions** sau **700 ngày**; **permanently delete noncurrent versions** sau **700 ngày**.

### Xem timeline
Màn hình review hiển thị **dòng thời gian** các transition và expiration cho **current** và **noncurrent versions**. Hài lòng → **Create rule** → rule chạy ngầm phía sau.

---

## 2. Tóm tắt

| Action | Ví dụ trong bài |
|---|---|
| Move current versions | IA 30d → Intelligent 60d → Glacier IR 90d → Flexible 180d → Deep Archive 365d |
| Move noncurrent versions | Glacier Flexible 90d |
| Expire current versions | 700 ngày |
| Permanently delete noncurrent | 700 ngày |
| Delete expired delete markers / incomplete MPU | (tùy chọn) |

💡 Lưu ý thời gian lưu tối thiểu: Standard-IA/One Zone-IA (30 ngày), Glacier IR/Flexible (90 ngày), Deep Archive (180 ngày) – chuyển/xóa sớm hơn vẫn bị tính phí phần còn lại.
