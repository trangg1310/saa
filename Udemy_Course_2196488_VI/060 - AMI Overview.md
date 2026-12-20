# Bài 060 – Tổng quan AMI (Amazon Machine Image)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ nói về thứ "vận hành" EC2 instance: **AMI – Amazon Machine Image**. AMI đại diện cho **một bản tùy biến của EC2 instance**. Có thể dùng AMI do AWS tạo, hoặc tự tùy biến AMI của riêng mình.

**AMI chứa gì?**
- Cấu hình phần mềm của riêng bạn,
- Hệ điều hành được định nghĩa và thiết lập,
- Công cụ giám sát (monitoring)…

Nếu tự tạo AMI, ta có **thời gian khởi động và cấu hình nhanh hơn**, vì mọi phần mềm muốn cài trên EC2 đã được **đóng gói sẵn (prepackaged)** trong AMI.

AMI được **xây dựng cho một Region cụ thể**, và có thể **copy sang Region khác** để tận dụng hạ tầng toàn cầu của AWS.

### Các loại AMI để khởi chạy EC2
1. **Public AMI** – do **AWS cung cấp**. Đó là thứ ta dùng từ đầu khóa học; **Amazon Linux 2 AMI** là AMI rất phổ biến do chính AWS cung cấp.
2. **AMI của riêng bạn** – bạn **tự tạo và tự duy trì**. Có công cụ để tự động hóa, nhưng đây là việc của người dùng cloud.
3. **AWS Marketplace AMI** – AMI do **người khác tạo** (và có thể **bán**). Các vendor thường tạo AMI với phần mềm và cấu hình tốt rồi bán trên marketplace để bạn mua và tiết kiệm thời gian. Bạn cũng có thể kinh doanh bằng cách bán AMI trên AWS Marketplace.

### Quy trình tạo AMI từ EC2 instance
1. **Khởi chạy** EC2 instance và **tùy biến** nó.
2. **Stop** instance để đảm bảo **toàn vẹn dữ liệu**.
3. **Build AMI** từ instance – phía sau sẽ tạo **EBS snapshots**.
4. **Khởi chạy instance** từ AMI đó.

Ví dụ: khởi chạy instance ở **us-east-1a**, tùy biến, tạo **custom AMI**. Rồi ở **us-east-1b** khởi chạy từ AMI đó → thực chất tạo một **bản sao** của EC2 instance. Ta sẽ làm ở bài sau.

---

## 2. Phân tích & tóm tắt kiến thức

| Loại AMI | Ai tạo | Ghi chú |
|---|---|---|
| **Public** | AWS | Amazon Linux 2, Ubuntu, Windows… |
| **Custom (của bạn)** | Bạn | Tự duy trì, boot nhanh hơn |
| **Marketplace** | Vendor / bên thứ 3 | Có thể trả phí, phần mềm cấu hình sẵn |

### Quy trình
`Launch & customize → Stop → Create Image (tạo EBS snapshots) → Launch từ AMI (cùng hoặc khác AZ)`

### Mẹo thi SAA
- AMI là **theo Region** → muốn dùng ở Region khác phải **copy AMI**.
- "Giảm thời gian khởi động / cài đặt" → **Golden AMI** (custom AMI cài sẵn) thay vì User Data dài.
- Kết hợp: **AMI** (cài sẵn phần tĩnh) + **User Data** (cấu hình động lúc boot).
- Tạo AMI = tạo **snapshot** của các EBS volume → AMI tốn phí lưu trữ snapshot.
