# Bài 112 – Thực hành Route 53 Health Checks

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Menu trái → **Health checks** → tạo **3 health check** cho 3 EC2.

### Health check #1 – us-east-1
- Tên `us-east-1`, **What to monitor: Endpoint**.
- Chỉ định bằng **IP address** (hoặc domain name) → dán IP instance us-east-1.
- **Port 80** (HTTP).
- **Path**: `/` (gốc website). Với ứng dụng thật, thường có path **`/health`** trả về tình trạng sức khỏe endpoint.
- **Advanced configuration**:
  - **Request interval**: **Standard (30 giây)** hoặc **Fast (10 giây)** – giữ Standard (Fast đắt hơn).
  - **Failure threshold**: số lần fail trước khi coi là lỗi.
  - **String matching**: tìm chuỗi trong **5.120 byte đầu** – có/không.
  - **Latency graphs**: theo dõi độ trễ theo thời gian.
  - **Invert health check status**: đảo trạng thái (healthy ↔ unhealthy).
  - **Disable** health check.
  - **Health checker regions**: tùy chỉnh hoặc **dùng recommended** (giữ recommended).
- **Get notified when health check fails**: tạo alarm – chọn **No**.
→ Create.

### Health check #2 và #3
- `ap-southeast-1`: IP instance Singapore → Create.
- `eu-central-1`: IP instance Frankfurt → Create.

### Làm hỏng một health check
Vào instance **Singapore** → **Security group** → **Edit inbound rules** → **xóa rule HTTP port 80** → health check ap-southeast-1 sẽ thành unhealthy.

Đợi một lúc: **2 healthy, 1 unhealthy**. Xem chi tiết (lần kiểm tra cuối…). Với cái unhealthy → **View last failed check**: **Connection timeout** – có thể request bị **firewall** chặn (firewall chính là security group) → hợp lý.

### Calculated health check
Tạo health check tên `calculated`, **What to monitor: Status of other health checks** → chọn 3 health check cần theo dõi.
- **Report healthy when**: **ít nhất 1**, **ít nhất 2**, hoặc **tất cả** đều healthy (AND / OR…). Có thể tạo quy tắc phức tạp.
- Chọn: healthy khi **tất cả** health check healthy → Create.
- Kết quả: calculated health check **unhealthy** vì một health check con đang unhealthy.

### Health check theo CloudWatch alarm
**What to monitor: State of CloudWatch alarm** → chọn Region và alarm (ví dụ alarm giám sát EC2 private). Đây là cách liên kết sức khỏe **tài nguyên private** vào health check Route 53. (Chưa tạo vì chưa có alarm.)

Bài sau sẽ dùng health check cùng với record Route 53.

---

## 2. Tóm tắt

| Health check | Cấu hình |
|---|---|
| `us-east-1`, `ap-southeast-1`, `eu-central-1` | Endpoint, IP, HTTP:80, path `/`, Standard 30s |
| `calculated` | Status of other health checks, healthy khi **tất cả** healthy |
| (CloudWatch alarm) | State of CloudWatch alarm – cho tài nguyên private |

### Các tùy chọn nâng cao
Interval 30s/10s · Failure threshold · **String matching** · Latency graph · **Invert** · Disable · Chọn Region checker · Alarm thông báo

### Bài học
- Xóa rule HTTP trong security group → health check **Connection timeout** → unhealthy.
- Calculated health check phản ánh trạng thái tổng hợp của các health check con.
