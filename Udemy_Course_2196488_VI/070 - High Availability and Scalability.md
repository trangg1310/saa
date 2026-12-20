# Bài 070 – High Availability và Scalability

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Bài ngắn để nắm khái niệm **scalability (khả năng mở rộng)** và **high availability (tính sẵn sàng cao)**. Đây là mức cơ bản – nếu đã tự tin có thể bỏ qua.

**Scalability** nghĩa là ứng dụng/hệ thống có thể **xử lý tải lớn hơn bằng cách thích ứng**. Có hai loại:
- **Vertical scalability** (mở rộng theo chiều dọc),
- **Horizontal scalability** (mở rộng theo chiều ngang), còn gọi là **elasticity**.

Scalability **khác** high availability – liên quan nhưng khác nhau. Ta dùng ví dụ **tổng đài (call center)** cho dễ hiểu.

### Vertical scalability
Nghĩa là **tăng kích thước instance**. Ví dụ: một nhân viên tổng đài **junior** mới tuyển, chỉ nhận được **5 cuộc gọi/phút**. Nhân viên **senior** giỏi hơn, nhận được **10 cuộc gọi/phút**. Ta đã "nâng cấp" junior thành senior – nhanh hơn, tốt hơn. Đó là vertical scaling – đi **lên**.

Trên EC2: ứng dụng chạy trên **t2.micro**, muốn nâng cấp lên **t2.large**.

**Khi nào dùng?** Rất phổ biến với **hệ thống không phân tán**, như **database** – ví dụ **RDS**, **ElastiCache** có thể scale dọc bằng cách nâng instance type bên dưới. Thường có **giới hạn** (giới hạn phần cứng), nhưng vertical scaling vẫn ổn cho nhiều use case.

### Horizontal scalability
Nghĩa là **tăng số lượng instance/hệ thống** cho ứng dụng. Tổng đài: một nhân viên bị quá tải → thay vì nâng cấp, tuyển **thêm nhân viên thứ hai** → gấp đôi năng lực; tuyển thêm người thứ ba… sáu người. Đó là horizontal scaling.

Horizontal scaling ngụ ý **hệ thống phân tán** – phổ biến với **web application** hoặc ứng dụng hiện đại. Nhưng **không phải ứng dụng nào cũng phân tán được**. Ngày nay scale ngang rất dễ nhờ cloud như Amazon EC2 – chỉ cần vài click là có instance mới.

### High Availability
Thường đi kèm horizontal scaling nhưng không phải luôn luôn. HA nghĩa là chạy ứng dụng/hệ thống ở **ít nhất 2 data center**, tức **2 Availability Zone** trên AWS. Mục tiêu: **sống sót khi mất một data center**.

Tổng đài: 3 nhân viên ở tòa nhà **New York**, 3 nhân viên ở tòa nhà **San Francisco**. Nếu New York mất internet/điện thoại, San Francisco vẫn nhận cuộc gọi → tổng đài **highly available**.

HA có thể:
- **Passive (thụ động)**: ví dụ **RDS Multi-AZ** (bản standby chờ sẵn).
- **Active (chủ động)**: khi có horizontal scaling – mọi tòa nhà cùng nhận cuộc gọi đồng thời.

### Áp dụng cho EC2
- **Vertical scaling**: tăng kích thước instance – **scale up / down**. Nhỏ nhất hiện nay **t2.nano** (0,5 GB RAM, 1 vCPU); lớn nhất ví dụ **u-12tb1.metal** (12,3 TB RAM, 448 vCPU).
- **Horizontal scaling**: tăng số instance – gọi là **scale out** (tăng) / **scale in** (giảm). Dùng với **Auto Scaling Group** và **Load Balancer**.
- **High availability**: chạy cùng ứng dụng trên **nhiều AZ** – **Auto Scaling Group multi-AZ**, **Load Balancer multi-AZ**.

Các thuật ngữ này rất cần khi đọc câu hỏi thi vì có thể bị đánh lừa. Hãy nhớ hình ảnh tổng đài.

---

## 2. Bảng tóm tắt

| Khái niệm | Nghĩa | Thuật ngữ AWS | Ví dụ |
|---|---|---|---|
| **Vertical scaling** | Tăng sức mạnh 1 máy | **Scale up / down** | t2.micro → t2.large; RDS, ElastiCache |
| **Horizontal scaling** (elasticity) | Tăng số lượng máy | **Scale out / in** | ASG, ELB |
| **High Availability** | Chạy ở ≥ 2 AZ, chịu được mất 1 AZ | **Multi-AZ** | ASG/ELB multi-AZ, RDS Multi-AZ |

### Mẹo thi
- "Scale up" ≠ "scale out" – đề hay đánh đố ở đây.
- HA **passive** (RDS Multi-AZ standby) vs **active** (nhiều instance cùng phục vụ).
- Database truyền thống thường scale **dọc**; web tier scale **ngang**.
