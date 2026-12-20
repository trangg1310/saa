# Bài 111 – Route 53: Health Checks

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Health check** là cách kiểm tra sức khỏe của **chủ yếu tài nguyên public** (cũng có cách cho tài nguyên private, xem bên dưới).

**Ví dụ:** 2 Load Balancer public ở 2 Region khác nhau, ứng dụng chạy ở cả hai → thiết lập **multi-region** để có HA ở cấp Region. Dùng Route 53 tạo DNS record: user truy cập `mydomain.com` được chuyển tới LB gần nhất (vd. latency record). Nhưng nếu **một Region sập**, không được gửi user tới đó → tạo **health check** cho us-east-1 và eu-west-1, **gắn vào record Route 53** → có **DNS failover tự động**.

### 3 loại health check
1. **Giám sát một endpoint** (public): ứng dụng, server, tài nguyên AWS khác.
2. **Giám sát các health check khác** – **Calculated Health Check**.
3. **Giám sát CloudWatch Alarm** – kiểm soát linh hoạt hơn, hữu ích cho **tài nguyên private**.

Health check có **metric riêng**, xem được trong **CloudWatch Metrics**.

### 1. Endpoint health check
- Health check cho ALB ở eu-west-1: **health checker của AWS đến từ khắp thế giới** – khoảng **15 health checker toàn cầu** gửi request tới endpoint public (theo route bạn đặt). Nhận **200 OK** (hoặc mã bạn định nghĩa) → healthy.
- Đặt được **ngưỡng healthy/unhealthy**.
- **Interval**: **30 giây** (thường) hoặc **10 giây** (**fast health check**, đắt hơn).
- Giao thức: **HTTP, HTTPS, TCP**.
- Quy tắc: nếu **hơn 18%** health checker báo healthy → Route 53 coi là **healthy**, ngược lại **unhealthy**.
- Có thể **chọn vị trí** health checker.
- Chỉ pass khi nhận status **2xx hoặc 3xx**.
- Với **phản hồi dạng text**, health checker có thể kiểm tra **5.120 byte đầu tiên** để tìm **chuỗi văn bản** cụ thể.
- ⚠️ **Mạng**: health checker phải **truy cập được** ALB/endpoint → phải **cho phép request đến từ dải IP của Route 53 health checkers** (dải IP có trên trang AWS).

### 2. Calculated Health Checks
- **Kết hợp kết quả nhiều health check** thành một.
- Ví dụ: 3 EC2, tạo 3 **child health check**, mỗi cái giám sát một EC2. Định nghĩa **parent health check** dựa trên các child.
- Điều kiện kết hợp: **OR, AND, NOT**.
- Giám sát **tới 256 child health check**; chỉ định **bao nhiêu child phải pass** để parent pass.
- Use case: **bảo trì website** mà không làm mọi health check fail.

### 3. Health check cho tài nguyên private
- Khó, vì health checker của Route 53 **ở internet công cộng**, **ngoài VPC** → không truy cập được endpoint private (VPC private hoặc on-premises).
- Cách làm: tạo **CloudWatch Metric** + **CloudWatch Alarm**, rồi **gán alarm cho health check**.
  - Giám sát sức khỏe EC2 trong **private subnet** bằng CloudWatch metric.
  - Metric vi phạm → **CloudWatch Alarm** chuyển sang ALARM.
  - Health check **tự động thành unhealthy**.
- → Cách phổ biến nhất để health check tài nguyên private.

---

## 2. Tóm tắt kiến thức

| Loại | Giám sát | Ghi chú |
|---|---|---|
| **Endpoint** | IP/domain public | ~**15** checker toàn cầu, **> 18%** healthy → healthy, 2xx/3xx, text match **5.120 byte** |
| **Calculated** | Các health check khác | **OR/AND/NOT**, tới **256** child |
| **CloudWatch Alarm** | Trạng thái alarm | Dùng cho **tài nguyên private** |

| Thông số | Giá trị |
|---|---|
| Interval | **30s** (standard) / **10s** (fast, đắt hơn) |
| Giao thức | HTTP, HTTPS, TCP |
| Metric | Xem trong CloudWatch |

### Mẹo thi SAA
- "Health check EC2/DB trong **private subnet**" → **CloudWatch Alarm + health check**.
- Health check fail dù app chạy → kiểm tra **security group cho phép IP của Route 53 health checkers**.
- Health check + record → **DNS failover tự động**.
