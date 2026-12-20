# Bài 123 – Case study: MyClothes.com (ứng dụng stateful)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

WhatIsTheTime.com là ứng dụng **stateless** – không cần database hay thông tin bên ngoài. Giờ đến ứng dụng **stateful**: **MyClothes.com** – bán quần áo online.
- Có **giỏ hàng (shopping cart)**, **hàng trăm user** cùng lúc.
- Muốn **scale ngang** và giữ **web tier stateless** nhất có thể, dù có trạng thái giỏ hàng.
- User **không được mất giỏ hàng** khi duyệt web.
- Lưu thông tin user (địa chỉ…) trong **database**, truy cập được từ mọi nơi.

### Vấn đề ban đầu
Kiến trúc như bài trước: Route 53, ELB Multi-AZ, ASG 3 AZ. User → ELB → instance 1 tạo giỏ hàng. Request tiếp theo → **instance khác** → **mất giỏ hàng**. Thêm hàng lần nữa → instance thứ ba → lại mất. User phát điên → "MyClothes.com tệ quá" → mất khách, mất tiền.

### Giải pháp 1 – ELB Stickiness (Session Affinity)
- Bật **ELB stickiness** → mọi request của user đi tới **cùng một instance** → giỏ hàng giữ được.
- **Nhưng**: nếu instance đó **bị terminate** → vẫn **mất giỏ hàng**. Có cải thiện nhưng chưa đủ.

### Giải pháp 2 – User Cookies
- Thay vì EC2 lưu giỏ hàng, **user (trình duyệt) lưu nội dung giỏ hàng** trong **web cookies**, gửi kèm mỗi lần kết nối load balancer.
- Instance nào cũng biết nội dung giỏ hàng → **stateless** – EC2 không cần biết chuyện trước đó.
- **Nhược điểm**:
  - **HTTP request nặng dần** vì gửi cả giỏ hàng.
  - **Rủi ro bảo mật**: cookie có thể bị **kẻ tấn công sửa** → EC2 phải **kiểm tra (validate)** nội dung cookie.
  - Cookie **< 4 KB** → chỉ lưu được ít thông tin, không chứa được dữ liệu lớn.
- Nhiều framework web dùng mẫu này.

### Giải pháp 3 – Server Session (ElastiCache)
- Chỉ gửi **session ID** trong cookie.
- Phía sau có **ElastiCache cluster**: khi thêm hàng, EC2 ghi **nội dung giỏ hàng** vào ElastiCache với khóa là **session ID**.
- Request tiếp theo tới EC2 khác → dùng session ID **tra giỏ hàng** từ ElastiCache.
- ElastiCache có hiệu năng **dưới mili-giây** → rất nhanh.
- Thay thế: **DynamoDB** (học sau).
- **An toàn hơn**: ElastiCache là **nguồn sự thật (source of truth)**, kẻ tấn công không sửa được. Mẫu này **rất phổ biến**.

### Lưu dữ liệu user – RDS
- Lưu địa chỉ, tên… → EC2 nói chuyện với **RDS** – phù hợp **lưu trữ lâu dài**.
- Mọi instance đều truy cập RDS → giải pháp stateless Multi-AZ.

### Scale đọc
User chủ yếu **duyệt web, đọc thông tin sản phẩm** → cần scale đọc:
- **Cách 1 – RDS Read Replicas**: **Master** nhận ghi, **tới 15 Read Replicas** nhận đọc.
- **Cách 2 – Lazy loading với cache**: EC2 hỏi ElastiCache trước; **miss** → đọc RDS rồi **ghi vào ElastiCache**; EC2 khác hỏi → **cache hit** → trả ngay.
  - Giảm traffic và CPU cho RDS, tăng hiệu năng.
  - Nhưng phải **bảo trì cache**, khó hơn, và phải làm **phía ứng dụng**.

### Sống sót qua thảm họa – Multi-AZ
- **Route 53** vốn đã highly available, không cần làm gì.
- **ELB Multi-AZ**, **ASG Multi-AZ**.
- **RDS Multi-AZ**: standby replica tiếp quản khi có sự cố.
- **ElastiCache Multi-AZ** (nếu dùng **Redis**).
→ Ứng dụng Multi-AZ toàn diện, chịu được mất một AZ.

### Security groups
- **ALB**: mở **HTTP/HTTPS từ mọi nơi**.
- **EC2**: chỉ nhận traffic từ **security group của load balancer**.
- **ElastiCache**: chỉ nhận từ **security group của EC2**.
- **RDS**: chỉ nhận từ **security group của EC2**.

### Tổng kết kiến trúc
- **ELB sticky sessions**.
- **Web client lưu cookies** → web app stateless.
- Hoặc **session ID + session cache** (ElastiCache; thay thế: DynamoDB).
- **ElastiCache** cache dữ liệu đọc từ RDS.
- **RDS** lưu dữ liệu user bền vững; **Read Replicas** scale đọc (hoặc ElastiCache).
- **Multi-AZ** cho disaster recovery.
- **Security group tham chiếu nhau** cho bảo mật chặt.

Đây là kiến trúc **3 tầng (three-tier)**: **client tier, web tier, database tier** – rất phổ biến. Chi phí có thể tăng, nhưng ta hiểu rõ **đánh đổi**: muốn Multi-AZ hay scale đọc thì phải trả thêm.

---

## 2. Tóm tắt kiến thức

### So sánh cách lưu trạng thái giỏ hàng
| Cách | Ưu | Nhược |
|---|---|---|
| **ELB Stickiness** | Dễ bật | Instance chết → mất dữ liệu; mất cân bằng tải |
| **User Cookies** | Stateless hoàn toàn | Request nặng, **< 4 KB**, có thể bị **sửa** (phải validate) |
| **Session ID + ElastiCache/DynamoDB** | Stateless, **an toàn**, nhanh (sub-ms) | Thêm thành phần cần quản lý |

### Scale đọc
| Cách | Ghi chú |
|---|---|
| **RDS Read Replicas** (≤ 15) | Không cần sửa logic cache |
| **ElastiCache lazy loading** | Giảm tải RDS mạnh, phải quản lý cache ở ứng dụng |

### Kiến trúc 3 tầng cuối cùng
```
Users → Route 53 → ALB (Multi-AZ; SG: 80/443 từ 0.0.0.0/0)
      → ASG EC2 (Multi-AZ; SG: chỉ từ SG ALB)
      → ElastiCache Redis (session + cache, Multi-AZ; SG: chỉ từ SG EC2)
      → RDS (Multi-AZ + Read Replicas; SG: chỉ từ SG EC2)
```
