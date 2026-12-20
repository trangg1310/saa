# Bài 095 – Bảo mật RDS & Aurora

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### At-rest encryption (mã hóa dữ liệu lưu trữ)
- Dữ liệu được **mã hóa trên volume**.
- **Master và mọi replica** được mã hóa bằng **KMS**.
- Được **định nghĩa lúc khởi tạo** (lần launch đầu tiên).
- Nếu **master không mã hóa** → **read replica không thể mã hóa**.
- Muốn mã hóa database **đang không mã hóa**: chụp **snapshot** → **restore snapshot thành database được mã hóa** (phải qua thao tác snapshot & restore).

### In-flight encryption (mã hóa khi truyền)
- Giữa client và database. Mọi database RDS/Aurora **sẵn sàng cho in-flight encryption theo mặc định**.
- Client phải dùng **TLS root certificates của AWS** (có trên website AWS).

### Xác thực database
- Kiểu cổ điển: **username + password**.
- Vì là AWS: có thể dùng **IAM roles** để kết nối – ví dụ EC2 có IAM role có thể **xác thực trực tiếp** vào database bằng role đó thay vì username/password → quản lý bảo mật tập trung qua IAM.

### Kiểm soát mạng
- Dùng **security groups**: cho phép/chặn port, IP, security group cụ thể.

### Không có SSH
- RDS và Aurora **không có SSH** vì là managed service – **trừ RDS Custom**.

### Audit Logs
- Bật **Audit Logs** để biết truy vấn nào được thực hiện theo thời gian, chuyện gì đang xảy ra trên database.
- Log **sẽ mất sau một thời gian** → muốn giữ lâu phải gửi tới **CloudWatch Logs**.

---

## 2. Tóm tắt kiến thức

| Hạng mục | Chi tiết |
|---|---|
| **At-rest** | **KMS**, bật **lúc tạo**; master không mã hóa → replica không mã hóa được |
| Mã hóa DB có sẵn | **Snapshot → restore thành DB encrypted** |
| **In-flight** | **TLS** mặc định, client dùng AWS TLS root certificates |
| **Authentication** | Username/password hoặc **IAM DB authentication** (IAM role) |
| **Network** | **Security groups** |
| **SSH** | Không (trừ **RDS Custom**) |
| **Audit logs** | Bật trên DB → gửi **CloudWatch Logs** để lưu lâu dài |

### Mẹo thi SAA
- "Mã hóa RDS đang chạy chưa mã hóa" → **snapshot → copy/restore encrypted**.
- "EC2 kết nối DB không cần lưu password" → **IAM database authentication**.
- "Lưu audit log lâu dài" → **CloudWatch Logs**.
