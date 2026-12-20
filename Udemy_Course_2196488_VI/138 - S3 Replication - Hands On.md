# Bài 138 – Thực hành S3 Replication

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Tạo 2 bucket
- **Bucket nguồn**: `s3-stephane-bucket-origin-v2`, Region **eu-west-1**. **Bật versioning** (replication chỉ chạy khi có versioning) → Create.
- **Bucket đích**: `s3-stephane-bucket-replica-v2`. Region có thể **giống** (SRR) hoặc **khác** – vd. **us-east-1** để sao chép từ châu Âu sang Mỹ. **Bật versioning** → Create.

Upload `beach.jpg` vào bucket nguồn – **chưa được sao chép** vì chưa cấu hình replication.

### Tạo replication rule
Bucket nguồn → tab **Management** → **Replication rules** (đang 0) → **Create replication rule**:
- Tên **DemoReplicationRule**, trạng thái **Enabled**.
- Source bucket giữ nguyên; **Rule scope**: **Apply to all objects in the bucket**.
- **Destination**: bucket trong **tài khoản này** (hoặc tài khoản khác) → nhập tên bucket đích. Region đích được nhận diện **us-east-1** → đây là **Cross-Region Replication**.
- **IAM role**: **Create new role**.
- Các thiết lập khác chưa cần → **Save**.

Hộp thoại hỏi: **Replicate existing objects?** Replication chỉ sao chép object **từ thời điểm bật** (upload mới). Muốn sao chép object cũ thì dùng **S3 Batch Operations** (tách biệt với replication). → Chọn **No**.

### Kiểm tra
- Refresh bucket đích → **chưa có** object (vì `beach.jpg` là object cũ).
- Upload `coffee.jpg` vào nguồn → Show versions: version ID (vd. `GBk…`).
- Khoảng **5–10 giây** sau, `coffee.jpg` xuất hiện ở bucket đích, và **version ID giống hệt** bucket nguồn → **version ID cũng được sao chép**.
- Muốn có `beach.jpg` ở đích → **upload lại** (tạo version mới `DK2…`) → được sao chép.

### Delete marker replication
Edit rule → **Delete marker replication**: mặc định **không** sao chép delete marker, nhưng có thể **bật** → Save.
- Xóa `coffee.jpg` ở nguồn → tạo **delete marker** (vì bucket có versioning).
- Đợi một chút → delete marker **được sao chép** sang bucket đích: ẩn version thì không thấy `coffee.jpg`, bật Show versions thì thấy – ở cả hai bucket.

### Permanent delete
Xóa **một version ID cụ thể** (permanent delete) của `beach.jpg` ở nguồn → **không được sao chép** → `beach.jpg` ở bucket đích **không bao giờ bị xóa**. Chỉ **delete marker** được sao chép, không phải lệnh xóa vĩnh viễn.

---

## 2. Tóm tắt

| Bước | Thiết lập |
|---|---|
| Bucket nguồn & đích | **Versioning enabled** cả hai |
| Replication rule | Management → Replication rules, scope: all objects |
| Destination | Cùng/khác tài khoản; khác Region = **CRR** |
| IAM role | Tạo mới |
| Existing objects | **No** (dùng **S3 Batch Operations** nếu cần) |
| Delete marker replication | Tắt mặc định, **có thể bật** |

### Kết quả quan sát
- Object **mới** sao chép sau vài giây, **cùng version ID**.
- Object **cũ** không sao chép.
- **Delete marker** được sao chép (nếu bật).
- **Permanent delete** (theo version ID) **không** sao chép.
