# Bài 051 – Tổng quan Elastic Network Interfaces (ENI)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ nói về **Elastic Network Interfaces (ENI)**. ENI là **thành phần logic trong VPC**, đại diện cho một **card mạng ảo**. ENI là thứ cho EC2 instance quyền truy cập mạng, nhưng cũng được dùng **bên ngoài EC2** (sẽ thấy sau trong khóa học).

Ví dụ: một AZ có một EC2 instance, gắn **eth0** – **ENI chính (primary)**, cung cấp kết nối mạng và **private IP** cho instance.

### Thuộc tính của ENI
- **Một Primary private IPv4** và **một hoặc nhiều secondary IPv4**. Có thể thêm **ENI thứ hai** vào EC2 (**eth1**), cung cấp thêm một private IPv4 khác.
- **Một Elastic IP (IPv4) cho mỗi private IPv4**, hoặc **một public IPv4** → có cả private và public IP.
- **Một hoặc nhiều security group** gắn vào ENI.
- **MAC address** và các thuộc tính khác.
- Có thể **tạo ENI độc lập** với EC2 instance, **gắn vào ngay (on the fly)** hoặc **di chuyển giữa các EC2 instance để failover**.
- ENI **gắn với một AZ cụ thể**: tạo ở AZ nào thì chỉ dùng được ở AZ đó.

### Failover bằng ENI
Có instance thứ hai với ENI riêng. Ta có thể **chuyển eth1 từ instance thứ nhất sang instance thứ hai** để chuyển **private IP** theo. Rất hữu ích cho **failover**: nếu EC2 được truy cập bằng **private IP tĩnh**, có thể di chuyển IP giữa hai instance khi một cái gặp sự cố.

---

## 2. Phân tích & tóm tắt kiến thức

| Thuộc tính ENI | Chi tiết |
|---|---|
| Là gì | Card mạng ảo trong VPC |
| Primary ENI (eth0) | Tạo cùng instance, **không tách rời** được |
| Secondary ENI (eth1…) | Tạo độc lập, gắn/gỡ/di chuyển được |
| IP | 1 primary private IPv4 + nhiều secondary; 1 Elastic IP/private IP; 1 public IPv4 |
| Security group | **Gắn vào ENI** (không phải trực tiếp vào instance) |
| Phạm vi | **Gắn với 1 AZ (subnet)** |
| Khác | MAC address, source/dest check… |

### Mẹo thi SAA
- "Failover nhanh bằng cách chuyển private IP tĩnh sang instance khác" → **di chuyển ENI**.
- ENI **không thể** gắn vào instance ở **AZ khác**.
- ENI còn được dùng bởi: Lambda trong VPC, VPC endpoints, RDS, ELB… (sẽ gặp sau).
- Muốn tìm hiểu sâu: bài blog AWS "ENI use cases" (giảng viên gợi ý trong khóa).
