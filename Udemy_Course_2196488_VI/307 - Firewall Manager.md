# Bài 307 – AWS Firewall Manager

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **AWS Firewall Manager** – dịch vụ **quản lý mọi rule tường lửa** trên **mọi account** của một **AWS Organization** – quản lý rule cho nhiều account cùng lúc.

### Security policy
**Security policy** là **tập rule bảo mật chung**, có thể là:
- **WAF rules** – áp cho ALB, API Gateway, CloudFront…;
- **Shield Advanced** – cho ALB, CLB, NLB, Elastic IP, CloudFront;
- **Security Group** chuẩn hóa cho EC2, ALB, ENI trong VPC;
- **AWS Network Firewall** ở cấp VPC (chưa học);
- **Amazon Route 53 Resolver DNS Firewall**.
→ Quản lý mọi tường lửa ở **một chỗ**.

- Policy **tạo ở cấp region**, rồi **áp cho mọi account** trong organization.
- Nếu tạo WAF rule cho ALB và **có ALB mới được tạo**, Firewall Manager **tự động áp cùng rule** cho ALB mới.

### WAF vs Firewall Manager vs Shield
Dùng **cùng nhau** để bảo vệ toàn diện:
- **WAF**: định nghĩa **Web ACL rule**. Cần **bảo vệ một lần (one-time)** → WAF là lựa chọn đúng.
- **Firewall Manager**: dùng WAF **trên nhiều account**, **tăng tốc cấu hình WAF**, **tự động bảo vệ tài nguyên mới** → quản lý WAF rule trong Firewall Manager; nó áp rule cho mọi account và tài nguyên tự động.
- **Shield Advanced**: bảo vệ **DDoS**, thêm tính năng trên WAF như **hỗ trợ từ Shield Response Team (SRT)**, **báo cáo nâng cao**, và **tự động tạo WAF rule**. Nếu thường xuyên bị DDoS → nên mua Shield Advanced. Firewall Manager cũng giúp **triển khai Shield Advanced** trên mọi account.

---

## 2. Phân tích & tóm tắt kiến thức

### Firewall Manager trong một bảng

| Thuộc tính | Giá trị |
|---|---|
| Phạm vi | **Mọi account trong AWS Organization** |
| Quản lý | **WAF**, **Shield Advanced**, **Security Groups**, **Network Firewall**, **Route 53 Resolver DNS Firewall** |
| Policy | Tạo **theo region**, áp toàn org |
| Tự động | Áp rule cho **tài nguyên mới** tạo sau |

### So sánh ba dịch vụ

| | **WAF** | **Shield Advanced** | **Firewall Manager** |
|---|---|---|---|
| Vai trò | Lọc **Layer 7** (Web ACL) | **Chống DDoS** nâng cao | **Quản lý tập trung** nhiều account |
| Dùng khi | Bảo vệ một ứng dụng | Hay bị DDoS, cần SRT | **Nhiều account**, tự động bảo vệ tài nguyên mới |

### 💡 Mẹo thi SAA
- **"Áp WAF rule / Security Group chuẩn cho mọi account trong Organization, kể cả tài nguyên mới"** → **Firewall Manager**.
