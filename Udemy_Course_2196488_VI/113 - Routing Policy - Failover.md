# Bài 113 – Routing Policy: Failover (Active-Passive)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Route 53 ở giữa, có hai EC2: một **primary** và một **secondary** (instance **disaster recovery**).

- **Primary record bắt buộc phải gắn health check**.
- Nếu health check **unhealthy** → Route 53 **tự động failover** sang EC2 thứ hai, trả kết quả của secondary.
- Secondary **cũng có thể** gắn health check (tùy chọn).
- **Chỉ có một primary và một secondary**.
- Client gửi DNS request sẽ tự động nhận tài nguyên được coi là **healthy**: primary healthy → trả primary; primary unhealthy → trả secondary → giúp thực hiện **failover**.

### Demo
Tạo record **`failover.stephanetheteacher.com`**, loại A:
1. Giá trị IP **eu-central-1** (gần giảng viên), routing policy **Failover**, **TTL 60 giây**. **Failover record type**: **Primary** hoặc **Secondary** → chọn **Primary**. **Bắt buộc gắn health check** → chọn health check `eu-central-1`. Record ID `EU`.
2. Add another record: cùng tên, IP **us-east-1**, Failover, TTL 60s, type **Secondary**. Gắn health check `us-east-1` (**tùy chọn**). Record ID `US`.
→ Create.

Hai health check đang healthy → truy cập `failover.stephanetheteacher.com` → "Hello World from **eu-central-1c**".

**Gây lỗi:** vào Region eu-central-1 → instance → security group → **Edit inbound rules** → **xóa rule HTTP port 80** → instance không truy cập được từ health checker. Đợi health check `eu-central-1` → **unhealthy**. Tab **Monitoring** cho thấy thời điểm chuyển unhealthy và **% health checker báo healthy** giảm từ 1 xuống 0.

Refresh trang → giờ là **us-east-1** → **failover hoạt động mượt mà**.

**Khôi phục:** thêm lại rule HTTP vào security group → health check pass → tự động **failback** về primary.

---

## 2. Tóm tắt kiến thức

| Đặc điểm | Failover Routing |
|---|---|
| Mô hình | **Active-Passive** |
| Record | **1 Primary + 1 Secondary** |
| Health check | **Bắt buộc với Primary**, tùy chọn với Secondary |
| Hành vi | Primary unhealthy → trả **Secondary**; hồi phục → về Primary |

### Mẹo thi SAA
- "Disaster recovery, chuyển sang site dự phòng khi site chính lỗi (DNS-level)" → **Failover routing + health check**.
- Secondary có thể là **trang tĩnh trên S3** (maintenance page) – mẫu kiến trúc phổ biến.
- Thời gian failover phụ thuộc **health check interval** + **TTL**.
