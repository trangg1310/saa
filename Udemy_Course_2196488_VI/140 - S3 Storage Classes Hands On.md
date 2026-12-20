# Bài 140 – Thực hành S3 Storage Classes

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Upload với storage class
Tạo bucket `s3-storage-classes-demos-2022` (Region bất kỳ) → Create. Upload `coffee.jpg` → mở **Properties** của upload → **Storage class**: danh sách các class với thông tin **thiết kế cho mục đích gì**, **số AZ**, **thời gian lưu tối thiểu**, **kích thước tối thiểu tính phí**, **phí giám sát & auto-tiering**:
- **Standard** – cơ bản, mặc định.
- **Intelligent-Tiering** – khi **không biết mẫu dữ liệu**, để AWS tự phân tầng.
- **Standard-IA** – ít truy cập nhưng vẫn **độ trễ thấp**.
- **One Zone-IA** – dữ liệu **tạo lại được**, chỉ lưu ở **1 AZ** → rủi ro mất object nếu AZ bị phá hủy.
- **Glacier Instant Retrieval**, **Glacier Flexible Retrieval**, **Glacier Deep Archive** – kèm điều kiện cụ thể.
- **Reduced Redundancy** – **đã ngừng (deprecated)**, không học.

Chọn **Standard-IA** → Upload → object hiển thị storage class **Standard-IA**.

### Đổi storage class
Object → **Properties** → **Storage class → Edit**:
- Chuyển sang **One Zone-IA** → Save → object giờ lưu ở **một zone**.
- Có thể đổi tiếp sang **Glacier Instant Retrieval** (được archive), hoặc **Intelligent-Tiering** (tự đặt tier phù hợp theo mẫu truy cập)…

### Tự động hóa bằng Lifecycle rules
Bucket → **Management** → **Create lifecycle rule** → tên **DemoRule**, **apply to all objects in the bucket**:
- **Move current versions of objects between storage classes**:
  - Sang **Standard-IA** sau **30 ngày**,
  - Sang **Intelligent-Tiering** sau **60 ngày**,
  - Sang **Glacier Flexible Retrieval** sau **180 ngày**…
- Xem lại các transition đã thiết lập.

→ Có thể **tự động chuyển** object giữa các tier.

---

## 2. Tóm tắt

| Cách đặt storage class | Ở đâu |
|---|---|
| Khi upload | Upload → Properties → **Storage class** |
| Đổi thủ công | Object → Properties → Storage class → **Edit** |
| Tự động | Bucket → Management → **Lifecycle rules** (transitions) |

💡 **Reduced Redundancy Storage (RRS)** đã deprecated – không xuất hiện trong đề thi mới.
