# Bài 076 – Thực hành Network Load Balancer (NLB)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Tạo NLB
**Create load balancer → Network Load Balancer**, tên **DemoNLB**, **Internet-facing**, **IPv4**.

**Network mapping**: chọn VPC, chọn **cả 3 AZ**. Mỗi AZ có một subnet và một **IPv4 do AWS gán** → mỗi AZ bật cho NLB sẽ có **một IPv4 cố định**. Nếu có Elastic IP, có thể dùng **Elastic IP cho từng AZ** thay thế.

**Security group**: giờ đã có thể gắn security group cho NLB (tính năng mới, được khuyến nghị). Tạo **demo-sg-nlb**, inbound **HTTP từ Anywhere**, outbound giữ nguyên → Create. Refresh, chọn demo-sg-nlb, bỏ default. Giống ALB, security group kiểm soát lưu lượng vào NLB.

**Listeners and routing**: protocol có **TCP, TCP_UDP, TLS, UDP** → chọn **TCP port 80**.

### Tạo target group cho NLB
**Create target group** (dành riêng cho NLB):
- Target type **Instances**, tên **demo-tg-nlb**.
- Protocol **TCP**, port **80** (vì dùng NLB), VPC như trước.
- **Health check**: có **TCP, HTTP, HTTPS** → vì EC2 chạy ứng dụng HTTP nên chọn **HTTP**.
- Advanced health check: **healthy threshold = 2**, **timeout = 2 giây**, **interval = 5 giây**.
- Register 2 instance → Include as pending → Create.

Quay lại NLB, refresh, chọn **demo-tg-nlb** → **Create load balancer** → đợi **Active**.

### Xử lý sự cố
Mở URL của NLB → **không chạy**. Vào target group: instance đang ở **initial** rồi thành **unhealthy** – health check thất bại.

Nguyên nhân: xem **security group của EC2** – inbound cho phép SSH từ mọi nơi và HTTP **chỉ từ security group của ALB** (bài trước). Cần cho phép thêm **HTTP từ security group của NLB**:
- Add rule: HTTP, source **demo-sg-nlb**, mô tả "Allow traffic from NLB" (rule cũ: "Allow traffic from ALB").

Đợi một chút → instance **healthy**. Refresh URL NLB → **Hello World** từ một IP; refresh thêm → IP đổi → đang **load balancing** giữa 2 instance.

### Dọn dẹp
Xóa **DemoNLB** để tránh chi phí; tùy chọn xóa target group **demo-tg-nlb** và security group của NLB (nên làm cho gọn).

---

## 2. Tóm tắt

| Thành phần | Cấu hình |
|---|---|
| NLB | DemoNLB, internet-facing, 3 AZ, **1 IPv4 cố định/AZ** (hoặc Elastic IP) |
| SG NLB | `demo-sg-nlb`: HTTP 80 từ 0.0.0.0/0 |
| Listener | **TCP:80** (hỗ trợ TCP, TCP_UDP, TLS, UDP) |
| Target group | `demo-tg-nlb`, TCP:80, health check **HTTP** (threshold 2, timeout 2s, interval 5s) |
| SG EC2 | Thêm inbound HTTP từ **SG của NLB** |

### Bài học
- Target **unhealthy** sau khi tạo LB → kiểm tra ngay **security group của EC2** có cho phép traffic từ LB không.
- NLB **hỗ trợ security group** (tính năng mới) → EC2 có thể tham chiếu SG của NLB.
- ⚠️ NLB **không có free tier** → xóa sau khi thực hành.
