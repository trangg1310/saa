# Bài 105 – Route 53: Chuẩn bị EC2 và ALB

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Trước khi thực hành Route 53, tạo **3 EC2 instance ở 3 Region khác nhau** và **1 ALB**.

### EC2 ở 3 Region
Mỗi Region: **Launch instance** với:
- **Amazon Linux 2**, **t2.micro**.
- **Không key pair** (dùng EC2 Instance Connect nếu cần).
- Security group mới: cho phép **SSH** và **HTTP** từ mọi nơi.
- **User data**: dùng script Route 53 của khóa học – vẫn in "Hello World", nhưng thêm **AZ** của instance (lấy qua biến môi trường `EC2_AVAIL_ZONE`) → biết thêm instance ở đâu.

Ba Region:
1. **Frankfurt (eu-central-1)**.
2. **N. Virginia (us-east-1)**.
3. **Singapore (ap-southeast-1)**.

### ALB ở Frankfurt
**Create load balancer → Application Load Balancer**:
- Tên **DemoRoute53ALB**, internet-facing, IPv4.
- Mapping: chọn 3 subnet.
- Security group: chọn security group vừa tạo (cho phép HTTP).
- Listener **HTTP:80** → forward tới **target group mới** loại **instances**, tên **demo-tg-route53** → đăng ký **instance ở Frankfurt** (include as pending) → Create target group.
- Quay lại, refresh, chọn target group → **Create load balancer**.

### Kiểm tra
Ghi lại IP & Region vào file text để dùng sau:
- Instance Frankfurt: `http://<IP>` → "Hello World from … **eu-central-1b**".
- Instance N. Virginia → "… **us-east-1a**".
- Instance Singapore → "… **ap-southeast-1b**".
- **DNS name của ALB** (có thể cần thời gian provision) → "Hello World from … eu-central-1b" (vì chỉ trỏ tới 1 instance).

Giữ thông tin này để dùng cho các bài sau.

---

## 2. Tóm tắt môi trường lab

| Tài nguyên | Region | Ghi chú |
|---|---|---|
| EC2 #1 | **eu-central-1** (Frankfurt) | Gắn vào ALB |
| EC2 #2 | **us-east-1** (N. Virginia) | |
| EC2 #3 | **ap-southeast-1** (Singapore) | |
| ALB `DemoRoute53ALB` | eu-central-1 | TG `demo-tg-route53` |

💡 Ghi lại **public IP + Region** của từng instance – sẽ dùng cho các routing policy (Weighted, Latency, Failover, Geolocation…). Lưu ý public IP **đổi khi stop/start**.
