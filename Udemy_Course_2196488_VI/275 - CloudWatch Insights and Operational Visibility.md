# Bài 275 – CloudWatch Insights và khả năng quan sát vận hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về các sản phẩm **Insights** của CloudWatch.

### 1. CloudWatch Container Insights
**Thu thập, tổng hợp, tóm tắt metric và log** từ **container**. Hỗ trợ container chạy trên **Amazon ECS**, **Amazon EKS**, **Kubernetes trên EC2**, và **Fargate** (cả ECS và EKS). Nhờ đó dễ dàng lấy metric và log container vào **dashboard chi tiết** trong CloudWatch.

Lưu ý: với **Kubernetes** (EKS hay Kubernetes trên EC2), Container Insights dùng **phiên bản container hóa của CloudWatch Agent** để phát hiện container.

### 2. CloudWatch Lambda Insights
Giải pháp **giám sát và troubleshoot** ứng dụng **serverless** trên **AWS Lambda**:
- Thu thập, tổng hợp, tóm tắt **metric cấp hệ thống**: **CPU time, memory, disk, network**;
- Thông tin về **cold start** và **Lambda worker shutdown**;
- Được cung cấp dưới dạng **Lambda Layer** – chạy bên cạnh Lambda;
- Tạo dashboard chuyên biệt **Lambda Insights**.
Dùng khi cần **giám sát rất chi tiết** ứng dụng serverless trên Lambda.

### 3. CloudWatch Contributor Insights
**Phân tích log** và tạo **time series** hiển thị dữ liệu **người đóng góp (contributor)**: ví dụ **Top-N contributor**, **tổng số contributor duy nhất** và mức sử dụng.
- Tìm **"top talkers"** trên mạng, hiểu **ai đang ảnh hưởng hiệu năng hệ thống**.
- Chạy trên mọi log do AWS sinh: **VPC Flow Logs**, **DNS logs**…
- Ví dụ: tìm **host xấu**, **người dùng mạng nặng nhất**, hoặc với DNS: **URL sinh nhiều lỗi nhất**.
- Ví dụ cụ thể: **VPC Flow Logs** → **CloudWatch Logs** → **Contributor Insights** → **top 10 IP** sinh nhiều traffic nhất trong VPC, xem là người tốt hay kẻ xấu.
- Hễ thấy **"top 10 contributor"**… → **Contributor Insights**.
- Tự tạo rule hoặc dùng **sample rule** AWS tạo sẵn; phía sau dùng **CloudWatch Logs**. Có **built-in rule** để phân tích metric từ dịch vụ AWS khác.

### 4. CloudWatch Application Insights
Cung cấp **dashboard tự động** hiển thị **vấn đề tiềm ẩn** với ứng dụng được giám sát, giúp **cô lập sự cố đang diễn ra**.
- Ứng dụng chạy trên **EC2**, chỉ một số công nghệ: **Java, .NET, Microsoft IIS**, database cụ thể…
- Liên kết với tài nguyên AWS khác: **EBS, RDS, ELB, ASG, Lambda, SQS, DynamoDB, S3, ECS, EKS, SNS, API Gateway**…
- Khi có sự cố, Application Insights **tự dựng dashboard** chỉ ra vấn đề tiềm ẩn với các dịch vụ. Dùng **SageMaker** (ML) nội bộ.
- **Tăng khả năng quan sát** sức khỏe ứng dụng, **giảm thời gian troubleshoot và sửa chữa**. Nếu vấn đề đến từ một dịch vụ AWS mà ứng dụng dùng, nó sẽ **hiện lên** trong dashboard.
- Mọi cảnh báo và phát hiện gửi tới **EventBridge** và **SSM OpsCenter**.

### Tóm tắt (chỉ cần biết ở mức cao)
- **Container Insights**: metric & log từ **ECS, EKS, Kubernetes trên EC2, Fargate**; với Kubernetes cần **agent**.
- **Lambda Insights**: metric chi tiết để troubleshoot ứng dụng serverless trên Lambda.
- **Contributor Insights**: tìm **Top-N contributor** qua CloudWatch Logs.
- **Application Insights**: **dashboard tự động** để troubleshoot ứng dụng và các dịch vụ AWS liên quan.

---

## 2. Phân tích & tóm tắt kiến thức

| Dịch vụ | Dùng cho | Từ khóa |
|---|---|---|
| **Container Insights** | ECS, EKS, K8s on EC2, Fargate | Metric/log **container** (K8s: agent dạng container) |
| **Lambda Insights** | Lambda | CPU, memory, **cold start** (Lambda Layer) |
| **Contributor Insights** | Log (VPC Flow Logs, DNS…) | **Top-N**, "top talkers", IP xấu |
| **Application Insights** | App trên EC2 (Java, .NET, IIS, DB) + tài nguyên liên quan | **Dashboard tự động**, ML (SageMaker), → EventBridge, OpsCenter |

### 💡 Mẹo thi SAA
- **"Tìm top 10 IP gây nhiều traffic nhất"** → **Contributor Insights** trên VPC Flow Logs.
- **"Giám sát metric container ECS/EKS"** → **Container Insights**.
- **"Tự động phát hiện & hiển thị vấn đề của ứng dụng .NET/Java và tài nguyên liên quan"** → **Application Insights**.
