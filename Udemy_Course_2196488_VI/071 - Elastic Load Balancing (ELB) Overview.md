# Bài 071 – Tổng quan Elastic Load Balancing (ELB)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Load balancing là gì?
**Load balancer** là một server (hoặc tập server) **chuyển tiếp lưu lượng nhận được tới nhiều EC2 instance/server phía sau (backend/downstream)**.

Ví dụ: 3 EC2 instance đứng sau một **Elastic Load Balancer** (thực chất là một tập server phía sau). User 1 kết nối → được gửi tới instance thứ nhất; user 2 → instance thứ hai; user 3 → instance thứ ba. Càng nhiều user, tải càng được **cân bằng** giữa các instance. User **không biết** mình đang kết nối tới instance nào – họ chỉ biết kết nối tới ELB, là **một endpoint duy nhất**.

### Tại sao dùng load balancer?
- **Phân tán tải** ra nhiều instance phía sau.
- **Một điểm truy cập (DNS) duy nhất** cho ứng dụng.
- **Xử lý mượt mà khi instance phía sau hỏng** – nhờ cơ chế **health check**, LB biết instance nào được/không được gửi traffic.
- **Health check** các instance.
- **SSL termination** (HTTPS) cho website.
- **Stickiness** bằng cookie.
- **High availability qua nhiều zone**.
- **Tách lưu lượng public và private**.

### Tại sao dùng ELB (Elastic Load Balancer)?
- ELB là **load balancer được quản lý (managed)**: AWS đảm bảo nó hoạt động, lo **nâng cấp, bảo trì, high availability**, và cung cấp một số tùy chỉnh cấu hình.
- Dùng ELB là lựa chọn hiển nhiên: **rẻ hơn tự dựng** load balancer, và tự quản lý thì **cực khổ** về khả năng mở rộng.
- **Tích hợp với nhiều dịch vụ AWS**: EC2, EC2 **Auto Scaling Groups**, **Amazon ECS**, **AWS Certificate Manager (ACM)**, **CloudWatch**, **Route 53**, **AWS WAF**, **AWS Global Accelerator**…

### Health Checks
Health check giúp ELB **kiểm tra EC2 instance có hoạt động đúng không** – nếu không, sẽ **không gửi traffic** tới đó. Rất quan trọng với load balancer.

Health check thực hiện trên một **port** và **route**. Ví dụ: protocol **HTTP**, port **4567**, endpoint **`/health`**. Nếu instance **không trả về OK** (thường là **HTTP 200**) → bị đánh dấu **unhealthy**, ELB không gửi traffic tới.

### 4 loại load balancer được quản lý trên AWS
1. **Classic Load Balancer (CLB)** – thế hệ cũ (v1), **2009**. Hỗ trợ **HTTP, HTTPS, TCP, SSL (secure TCP)**. AWS **không muốn bạn dùng nữa** – hiển thị là **deprecated** trong console nhưng vẫn dùng được.
2. **Application Load Balancer (ALB)** – thế hệ mới (v2), **2016**. Hỗ trợ **HTTP, HTTPS, WebSocket**.
3. **Network Load Balancer (NLB)** – thế hệ mới, **2017**. Hỗ trợ **TCP, TLS (secure TCP), UDP**.
4. **Gateway Load Balancer (GWLB)** – **2020**. Hoạt động ở **tầng mạng – Layer 3**, giao thức **IP**.

**Khuyến nghị dùng load balancer thế hệ mới** vì nhiều tính năng hơn.

Một số load balancer có thể là **internal (private)** – truy cập nội bộ, hoặc **external (public)** – cho website và ứng dụng public.

### Bảo mật Load Balancer
- User truy cập LB **từ mọi nơi** qua HTTP/HTTPS → security group của LB: **port 80 hoặc 443**, source **0.0.0.0/0**.
- Điểm hay: **EC2 instance chỉ nên cho phép lưu lượng đến trực tiếp từ load balancer**. Security group của EC2: cho phép **HTTP port 80**, **source không phải dải IP mà là security group của load balancer**.
- Tức là **liên kết security group của EC2 với security group của LB** → EC2 chỉ nhận traffic **xuất phát từ load balancer** – cơ chế bảo mật nâng cao.

---

## 2. Phân tích & tóm tắt kiến thức

### So sánh các loại ELB
| Loại | Năm | Tầng | Giao thức | Ghi chú |
|---|---|---|---|---|
| **CLB** | 2009 | L4 & L7 | HTTP, HTTPS, TCP, SSL | Deprecated |
| **ALB** | 2016 | **L7** | HTTP, HTTPS, **WebSocket** | Routing theo path/host/query |
| **NLB** | 2017 | **L4** | **TCP, TLS, UDP** | Hiệu năng cực cao, IP tĩnh |
| **GWLB** | 2020 | **L3** | **IP** (GENEVE) | Thiết bị ảo bảo mật bên thứ 3 |

### Mô hình security group chuẩn
```
Internet ──(80/443 từ 0.0.0.0/0)──> [SG của LB] ──(80, source = SG của LB)──> [SG của EC2]
```

### Mẹo thi SAA
- EC2 chỉ nhận traffic từ LB → **source = security group của LB** (không dùng IP).
- Instance unhealthy → LB **ngừng gửi traffic** tới nó.
- ELB tích hợp **ACM** (SSL), **WAF**, **Route 53**, **Global Accelerator**.
