# Bài 126 – Tổng quan AWS Elastic Beanstalk

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Vấn đề
Đến giờ, khi triển khai ứng dụng ta luôn dùng cùng kiến trúc: **load balancer** nhận request → **ASG** trải qua nhiều AZ với EC2 → backend có **data subnet** chứa **RDS** (có replica…) → có thể thêm tầng cache **ElastiCache**.

Nếu có nhiều ứng dụng cần triển khai theo cùng kiến trúc, **tạo lại mỗi lần rất mệt**. Với developer:
- Quản lý hạ tầng phức tạp, không muốn cấu hình database, load balancer…
- Muốn mọi thứ **tự mở rộng**.
- **Chỉ muốn code chạy**, không lo phần khác.
- Phát triển bằng nhiều ngôn ngữ, nhiều ứng dụng, nhiều môi trường → muốn **một cách triển khai duy nhất**.
→ Đó là lúc dùng **Beanstalk**.

### Elastic Beanstalk là gì?
- Góc nhìn **lấy developer làm trung tâm (developer-centric)** để triển khai ứng dụng trên AWS.
- Từ **một giao diện duy nhất**, tái sử dụng các thành phần đã học: **EC2, ASG, ELB, RDS**…
- Là **managed service** tự triển khai hết: **cấp phát capacity**, **cấu hình load balancer**, **scaling**, **giám sát sức khỏe ứng dụng**, **cấu hình instance**…
- **Trách nhiệm duy nhất của developer là code**. Vẫn có **toàn quyền cấu hình** từng thành phần, nhưng được gói chung trong Beanstalk.
- Có cách **cập nhật ứng dụng** rất hay.
- **Beanstalk miễn phí**, chỉ trả tiền cho **tài nguyên bên dưới** (instance, ASG, ELB…).

### Thành phần
- **Application**: tập hợp các thành phần Beanstalk (environments, versions, configurations…).
- **Application Version**: một lần lặp của code – version 1, 2, 3…
- **Environment**: tập tài nguyên chạy **một application version** cụ thể. **Mỗi environment chỉ chạy một version tại một thời điểm**, nhưng có thể **cập nhật** từ version 1 lên version 2.
  - **Tiers**: **Web Server Environment Tier** và **Worker Environment Tier**.
  - Có thể tạo **nhiều environment**: **dev, test, prod**…

**Quy trình:** tạo application → **upload version** → **launch environment** → **quản lý vòng đời environment**. Muốn lặp: upload version mới → deploy lại vào environment.

### Nền tảng hỗ trợ
**Go, Java SE, Java với Tomcat, .NET Core trên Linux, .NET trên Windows Server, Node.js, PHP, Python, Ruby, Packer Builder, Single Docker Container, Multi-container Docker, Preconfigured Docker** → gần như triển khai được mọi thứ.

### Web Server Tier vs Worker Tier
- **Web Tier**: kiến trúc truyền thống – **load balancer** → **ASG** gồm nhiều EC2 làm **web server**.
- **Worker Tier**: **không có client truy cập trực tiếp** EC2. Dùng **SQS queue** (hàng đợi tin nhắn): tin nhắn được gửi vào SQS, EC2 là **worker** **kéo (pull) tin nhắn** để xử lý. Worker environment **scale theo số lượng tin nhắn SQS** – càng nhiều tin nhắn, càng nhiều EC2.
- Kết hợp: **web environment đẩy tin nhắn** vào SQS của worker environment.

### Các chế độ triển khai (deployment modes)
- **Single Instance**: tốt cho **development** – một EC2 với **Elastic IP**, có thể kèm RDS…, tất cả dựa trên một instance.
- **High Availability with Load Balancer**: tốt cho **production** – load balancer phân phối tải tới nhiều EC2 trong **ASG** trải **nhiều AZ**, RDS cũng có thể **Multi-AZ** (master + standby).

---

## 2. Tóm tắt kiến thức

| Khái niệm | Ý nghĩa |
|---|---|
| **Application** | Tập hợp environments, versions, configs |
| **Version** | Một bản code (v1, v2…) |
| **Environment** | Tài nguyên chạy **1 version** (dev/test/prod) |
| **Web tier** | ELB + ASG EC2 |
| **Worker tier** | **SQS** + EC2 worker, scale theo **số message** |

| Deployment mode | Dùng cho |
|---|---|
| **Single instance** (EC2 + EIP) | **Dev** |
| **High availability** (ELB + ASG Multi-AZ + RDS Multi-AZ) | **Prod** |

### Mẹo thi SAA
- "Developer chỉ muốn upload code, AWS lo hạ tầng (ELB, ASG, EC2, monitoring)" → **Elastic Beanstalk**.
- Beanstalk **miễn phí**, trả tiền tài nguyên bên dưới.
- Beanstalk là **PaaS**, phía sau dùng **CloudFormation** (bài 127).
- "Xử lý tác vụ nền từ hàng đợi" → **Worker tier + SQS**.
