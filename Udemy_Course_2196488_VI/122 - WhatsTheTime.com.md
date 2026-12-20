# Bài 122 – Case study: WhatIsTheTime.com (ứng dụng stateless)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**WhatIsTheTime.com** cho phép mọi người biết **bây giờ là mấy giờ**. Nghe ngớ ngẩn nhưng đơn giản đến mức ai cũng hiểu, nên có thể bàn sâu.
- **Không cần database** – mỗi server tự biết giờ.
- Muốn **bắt đầu nhỏ**, chấp nhận **downtime**.
- Nhưng ứng dụng có thể ngày càng phổ biến → cần **scale dọc và ngang**, và có thể **loại bỏ downtime**.

Hãy đi qua hành trình của Solutions Architect cho ứng dụng này.

### Bước 1 – Bắt đầu đơn giản
- Một **t2.micro** public. User hỏi "mấy giờ rồi?" → "5:30 chiều". Xong!
- Gắn **Elastic IP** để có **IP tĩnh** phòng khi khởi động lại.
- Đây là **PoC (proof of concept)** đầu tiên, chạy tốt, user phản hồi tích cực.

### Bước 2 – Scale dọc (vertical)
- User giới thiệu bạn bè → **traffic tăng**, t2.micro không đủ.
- Thay bằng instance lớn hơn – **M5.large**: **stop** instance → **đổi instance type** → **start** lại.
- Vẫn **cùng public IP** nhờ Elastic IP → user vẫn truy cập được.
- Nhưng có **downtime** trong lúc nâng cấp → user không vui. Chạy được nhưng không tốt.

### Bước 3 – Scale ngang (horizontal) với Elastic IP
- Rất phổ biến → thêm nhiều EC2 **M5.large**, **mỗi cái một Elastic IP** → 3 EC2, 3 Elastic IP.
- User phải **biết chính xác 3 Elastic IP** để kết nối.
- Bắt đầu chạm giới hạn: user phải biết ngày càng nhiều IP, phải quản lý nhiều hạ tầng.

### Bước 4 – Dùng Route 53 (bỏ Elastic IP)
- Bỏ Elastic IP vì khó quản lý – mặc định chỉ **5 Elastic IP mỗi Region mỗi tài khoản**.
- Dùng **Route 53**: URL `api.whatisthetime.com`, **A record**, **TTL 1 giờ** → trả về **danh sách IP** của các EC2.
- IP có thể đổi theo thời gian, ta cập nhật Route 53 cho đồng bộ → **không còn Elastic IP** phải quản lý.
- **Vấn đề**: muốn thêm/bớt instance linh hoạt. Khi **bớt một instance**, user đang kết nối tới nó vẫn dùng kết quả DNS cũ trong **1 giờ (TTL)** → cố kết nối tới instance đã không còn → nghĩ ứng dụng **bị sập** → rất tệ.

### Bước 5 – Thêm Load Balancer
- EC2 giờ là **private**, khởi chạy thủ công 3 M5.large trong **cùng một AZ**.
- Thêm **ELB public** với **health check** → instance lỗi không nhận traffic.
- Hạn chế traffic giữa ELB và EC2 bằng **security group tham chiếu security group của ELB**.
- DNS: **không dùng A record** được vì IP của load balancer thay đổi liên tục → dùng **Alias record** trỏ Route 53 tới ELB.
- User kết nối LB, LB phân phối traffic tới EC2. Thêm/bớt instance và đăng ký vào LB **không gây downtime** nhờ health check.
- Nhưng **thêm/bớt instance thủ công** khá vất vả.

### Bước 6 – Auto Scaling Group
- Route 53 → ELB → **ASG** quản lý EC2 private trong một AZ.
- **Scale theo nhu cầu**: buổi sáng ít người hỏi giờ, buổi tối lúc tan làm nhiều người hỏi → scale in/out.
- Ứng dụng: **không downtime, auto-scaling, load balanced** → kiến trúc khá ổn định.
- **Nhưng**: có **động đất**, **AZ 1 sập** → ứng dụng **sập hoàn toàn**. AWS khuyên: chưa triển khai **Multi-AZ**.

### Bước 7 – Multi-AZ
- ELB **Multi-AZ** (AZ 1–3) + health check.
- ASG **trải qua nhiều AZ**: vd. 2 instance ở AZ1, 2 ở AZ2, 1 ở AZ3.
- AZ 1 sập → vẫn còn AZ2 và AZ3 phục vụ → ứng dụng **multi-AZ, highly available, chịu lỗi**.

### Bước 8 – Tối ưu chi phí
- Biết chắc luôn có ít nhất 2 instance chạy cả năm (mỗi AZ ít nhất một) → **Reserved Instances** cho **min capacity** của ASG → tiết kiệm nhiều.
- Instance mới tạm thời → **On-Demand**; hoặc táo bạo hơn dùng **Spot** (rẻ hơn nhưng có thể bị terminate).

→ Kiến trúc đi từ ứng dụng nhỏ tới **load balanced, ASG, multi-AZ, health check, reserved instances**. Vai trò của Solutions Architect: **hiểu yêu cầu và thiết kế đáp ứng** – đây là thứ đề thi kiểm tra.

### Ôn lại những gì đã bàn
- **Public IP vs private IP** của EC2 – vị trí trong sơ đồ kiến trúc.
- Lợi ích của **Elastic IP vs Route 53 vs Load Balancer**.
- Vì **TTL** của Route 53 nên không dùng được A record → **Load Balancer + Alias record**.
- Quản lý EC2 thủ công quá vất vả → **ASG** (còn giúp tiết kiệm vì scale theo nhu cầu).
- **Multi-AZ** để sống sót qua thảm họa.
- **ELB health check** – chỉ instance phản hồi đúng mới nhận traffic.
- **Security group**: EC2 chỉ nhận traffic từ ELB.
- **Reserved Instances** cho capacity tối thiểu để tiết kiệm chi phí.

---

## 2. Sơ đồ tiến hóa kiến trúc

| Bước | Kiến trúc | Vấn đề còn lại |
|---|---|---|
| 1 | 1 EC2 t2.micro + **Elastic IP** | Không chịu được tải |
| 2 | **Scale up** lên M5.large | **Downtime** khi nâng cấp |
| 3 | Nhiều EC2 + nhiều EIP | User phải biết nhiều IP; giới hạn 5 EIP |
| 4 | **Route 53 A record** (TTL 1h) | Bớt instance → user bị lỗi do **TTL cache** |
| 5 | **ELB + health check**, EC2 private, **Alias** | Thêm/bớt thủ công |
| 6 | **ASG** | Chỉ 1 AZ → AZ sập là sập hết |
| 7 | **Multi-AZ** ELB + ASG | Chi phí |
| 8 | **Reserved** (min capacity) + On-Demand/Spot | ✅ |

### Kiến trúc cuối cùng
```
Users → Route 53 (Alias) → ELB (Multi-AZ, health check)
      → ASG (AZ1, AZ2, AZ3, EC2 private; SG chỉ nhận từ ELB)
      → Reserved cho min capacity, On-Demand/Spot cho phần tăng thêm
```
