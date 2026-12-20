# Bài 121 – Tổng quan phần thảo luận Solutions Architecture

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Đến giờ ta học từng công nghệ riêng lẻ, nhưng ở đây sẽ học **cách chúng kết hợp với nhau** → **kiến trúc giải pháp (solution architecture)**. Với giảng viên, đây là phần **hay nhất** và tự hào nhất của khóa học – ít nơi nào dạy cách nhìn tổng thể các công nghệ phối hợp thành một kiến trúc.

Bạn cần **hiểu 100%** mọi thứ trong section này trước khi thi, vì đây là **kiến trúc giải pháp thuần túy**.

Ta sẽ thảo luận cách tư duy về kiến trúc **theo từng bước lặp (iteratively)** qua các case study đơn giản:
- **WhatIsTheTime.com**
- **MyClothes.com**
- **MyWordPress.com**
- **Khởi tạo ứng dụng nhanh (Instantiating applications quickly)**
- **Elastic Beanstalk**

Sẽ là một tiến trình tự nhiên, **phức tạp dần**, giúp có góc nhìn tốt về **EC2, ELB, ASG, EBS, EFS, RDS, ElastiCache, Route 53**… và cách chúng ghép lại với nhau.

---

## 2. Tóm tắt

| Case study | Chủ đề chính |
|---|---|
| WhatIsTheTime.com | Ứng dụng **stateless**: EIP → Route 53 → ELB → ASG → Multi-AZ → Reserved |
| MyClothes.com | Ứng dụng **stateful**: session, cookies, ElastiCache, RDS, read replicas |
| MyWordPress.com | Lưu trữ dùng chung: **EBS vs EFS** |
| Instantiating quickly | **Golden AMI, User Data, snapshot** |
| Beanstalk | Triển khai ứng dụng được quản lý |

💡 Mục tiêu: hiểu **yêu cầu** → chọn **kiến trúc** phù hợp, nắm rõ **đánh đổi (trade-off)** về chi phí, hiệu năng, tính sẵn sàng.
