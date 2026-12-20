# Bài 217 – Lambda trong VPC

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về vài kiến thức mạng cơ bản cho Lambda.

### Mặc định: Lambda chạy ngoài VPC của bạn
Mặc định, function được khởi chạy **bên ngoài VPC của bạn** – thực ra trong một **VPC do AWS sở hữu**. Vì vậy bạn **không truy cập được tài nguyên trong VPC của mình**: RDS database, ElastiCache, **internal load balancer**… Lambda sẽ không truy cập được.
- **Được**: gọi **public API trên Internet**; truy cập **DynamoDB** (vì DynamoDB là tài nguyên public trên AWS cloud).
- **Không được**: **RDS private** – không có kết nối.

### Chạy Lambda trong VPC
Bạn phải **khởi chạy Lambda trong VPC**. Cần chỉ định **VPC ID**, **subnet** muốn chạy, và **gắn security group** cho Lambda. Khi đó Lambda có **Elastic Network Interface (ENI)** trong subnet → truy cập được, ví dụ, **Amazon RDS** chạy trong VPC. Đó là cách chạy Lambda trong **private subnet** và có **kết nối private** tới mọi thứ trong VPC.

### Use case chính: Lambda + RDS Proxy
RDS nằm trong private subnet, Lambda truy cập trực tiếp. Vấn đề: nếu truy cập RDS trực tiếp, khi có **rất nhiều function xuất hiện rồi biến mất** theo thời gian, sẽ có **quá nhiều kết nối mở** dưới tải cao → **timeout** và sự cố.

Thay vào đó, khởi chạy **RDS Proxy**: proxy **gom (pool) kết nối** và kết nối tới RDS với **ít kết nối hơn**. Lambda kết nối tới RDS Proxy, Proxy kết nối tới RDS instance → giải quyết vấn đề kiến trúc.

**Ba lợi ích của RDS Proxy:**
1. **Tăng khả năng mở rộng** nhờ **gom và chia sẻ kết nối DB**;
2. **Tăng tính sẵn sàng**: khi **failover**, **giảm 66% thời gian failover** và **giữ nguyên kết nối** (cho RDS và Aurora);
3. **Bắt buộc IAM authentication** ở cấp RDS Proxy, lưu thông tin đăng nhập trong **Secrets Manager**.

Để Lambda kết nối được RDS Proxy, **phải chạy Lambda trong VPC**, vì **RDS Proxy không bao giờ public**. Nếu Lambda chạy public sẽ **không có kết nối mạng** tới RDS Proxy. Hiểu điều này giúp bạn giải được một hai câu trong đề.

---

## 2. Phân tích & tóm tắt kiến thức

### Mặc định vs Trong VPC

| | **Mặc định (ngoài VPC)** | **Trong VPC** |
|---|---|---|
| Nơi chạy | VPC của AWS | **Subnet của bạn** (qua **ENI**) |
| Internet / public API | ✅ | Chỉ khi có **NAT Gateway** (Lambda trong VPC **không có public IP**) |
| DynamoDB, S3 | ✅ (public endpoint) | Qua **NAT** hoặc **VPC Endpoint** |
| RDS / ElastiCache / internal ALB private | ❌ | ✅ |
| Cấu hình | – | **VPC ID + subnets + security group** |
| Quyền IAM cần | – | `AWSLambdaVPCAccessExecutionRole` (tạo ENI) |

### Kiến trúc Lambda + RDS Proxy
```text
VPC
 ├─ Private subnet: Lambda (ENI) ──► RDS Proxy ──(ít kết nối, pooled)──► RDS / Aurora
 │                                       │
 │                               IAM auth + Secrets Manager
```

### Lợi ích RDS Proxy

| Lợi ích | Chi tiết |
|---|---|
| Scalability | **Connection pooling** – tránh "connection storm" từ Lambda |
| Availability | Failover nhanh hơn **tới 66%**, giữ kết nối |
| Security | Bắt buộc **IAM auth**, credential trong **Secrets Manager** |
| Mạng | **Không bao giờ public** → Lambda **phải ở trong VPC** |

### 💡 Mẹo thi SAA
- **"Lambda không truy cập được RDS private"** → cấu hình **Lambda trong VPC** (subnet + SG).
- **"Lambda trong VPC không gọi được Internet"** → thêm **NAT Gateway** ở public subnet (route từ private subnet).
- **"Lambda mở quá nhiều kết nối, RDS bị TooManyConnections"** → **RDS Proxy**.
- Cold start Lambda trong VPC **không còn là vấn đề lớn** từ cải tiến 2019 (Hyperplane ENI).
