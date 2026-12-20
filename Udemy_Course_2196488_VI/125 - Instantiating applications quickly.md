# Bài 125 – Khởi tạo ứng dụng nhanh

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Trong các bài thảo luận kiến trúc, ta chưa bàn cách **cài đặt và triển khai ứng dụng** lên EC2. Khi khởi chạy full stack, có thể mất nhiều thời gian để **cài ứng dụng, nạp/khôi phục dữ liệu, cấu hình**, rồi mới chạy ứng dụng. Làm sao tăng tốc? Tận dụng lợi thế của cloud.

### EC2 Instances
- **Golden AMI**: cài **ứng dụng, các phụ thuộc OS**… **trước**, rồi **tạo AMI** từ đó. Các EC2 sau **khởi chạy trực tiếp từ golden AMI** → không phải cài lại, mọi thứ sẵn sàng → **cách nhanh nhất** để khởi động EC2. Mẫu rất phổ biến trên cloud.
- **Bootstrap bằng EC2 User Data**: cấu hình instance khi khởi động lần đầu. Cũng có thể cài ứng dụng, phụ thuộc OS… nhưng **rất chậm**, và không muốn mỗi instance phải lặp lại cùng việc nếu có thể tránh. Phù hợp cho **cấu hình động** – vd. lấy **URL database**, **password**…
- **Hybrid**: kết hợp **Golden AMI + User Data** – AMI cài sẵn, user data cấu hình động. **Elastic Beanstalk** dùng chính nguyên tắc hybrid này.

### RDS Databases
- **Restore từ snapshot** → database đã có **schema và dữ liệu** sẵn – tốt hơn nhiều so với chạy một câu **INSERT** lớn tốn rất lâu.

### EBS Volumes
- **Restore từ snapshot** → không phải dùng đĩa trống chưa format; snapshot **đã được format** đúng và **có dữ liệu** cần thiết.

Đây là những điều Solutions Architect cần hiểu khi đi thi: tăng tốc khởi động EC2, RDS, EBS bằng **Golden AMI, User Data, RDS snapshot, EBS snapshot**.

---

## 2. Tóm tắt kiến thức

| Tài nguyên | Cách tăng tốc | Ghi chú |
|---|---|---|
| **EC2** | **Golden AMI** | Cài sẵn app + phụ thuộc → boot nhanh nhất |
| **EC2** | **User Data** | Cấu hình **động** (DB URL, secrets); cài đặt thì chậm |
| **EC2** | **Hybrid** AMI + User Data | Elastic Beanstalk dùng mô hình này |
| **RDS** | **Restore from snapshot** | Có sẵn schema + data |
| **EBS** | **Restore from snapshot** | Đã format, có sẵn data |

### Mẹo thi SAA
- "Giảm thời gian khởi động instance trong ASG" → **Golden AMI**.
- "Thông tin cấu hình thay đổi theo môi trường lúc boot" → **User Data** (kết hợp SSM Parameter Store/Secrets Manager).
