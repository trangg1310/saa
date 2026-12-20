# Bài 206 – Amazon EKS: Tổng quan

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ nói về cách khác để chạy container trên AWS: **Amazon EKS**. **EKS** là **Amazon Elastic Kubernetes Service** – như tên gọi, đó là cách **khởi chạy và quản lý Kubernetes cluster trên AWS**.

### Kubernetes là gì
Kubernetes là **hệ thống mã nguồn mở** để **tự động triển khai, scale và quản lý** ứng dụng container hóa (thường là Docker).
- Là **phương án thay thế ECS**, cùng mục tiêu là chạy container, nhưng **API rất khác**.
- ECS **không phải mã nguồn mở**, còn Kubernetes **mã nguồn mở** và được **nhiều nhà cung cấp cloud** dùng → mang lại sự **chuẩn hóa**.

### Launch mode
EKS hỗ trợ hai chế độ:
- **EC2 launch mode**: triển khai **worker node** là các EC2 instance;
- **Fargate mode**: triển khai **container serverless** trong EKS cluster.

### Use case
Công ty bạn **đã dùng Kubernetes on-premises**, hoặc **đã dùng Kubernetes ở cloud khác**, hoặc đơn giản muốn dùng **Kubernetes API**, và muốn AWS quản lý Kubernetes cluster → dùng **Amazon EKS**.

Với góc nhìn đề thi, Kubernetes là **cloud-agnostic** (không phụ thuộc cloud) – dùng được trên mọi cloud như **Azure, Google Cloud**… Nên nếu bạn đang cố **di chuyển giữa các cloud** hoặc di chuyển container, **EKS có thể là giải pháp đơn giản hơn nhiều**.

### Sơ đồ
Một VPC, **3 AZ**, chia **public subnet** và **private subnet**. Tạo **EKS Worker Node** – ví dụ EC2 instance – mỗi node chạy các **EKS Pod**. Pod rất giống ECS task, nhưng về tên gọi: **hễ thấy "pod" là liên quan tới Kubernetes**. Các node có thể được quản lý bởi **Auto Scaling Group**.

Rất giống ECS: muốn expose **Kubernetes Service**, có thể dựng **load balancer private** hoặc **public** để nói chuyện với web.

### Các loại node của EKS
1. **Managed Node Groups**: **AWS tạo và quản lý node** (EC2) cho bạn. Các node thuộc một **ASG do chính EKS quản lý**. Hỗ trợ **On-Demand** và **Spot**.
2. **Self-Managed Nodes**: khi muốn **tùy biến và kiểm soát nhiều hơn**. Bạn tự tạo node, **đăng ký vào EKS cluster**, tự quản lý node trong ASG. Có thể dùng **Amazon EKS Optimized AMI** dựng sẵn (tiết kiệm thời gian) hoặc **tự build AMI** (phức tạp hơn). Cũng hỗ trợ On-Demand và Spot.
3. **AWS Fargate**: không muốn thấy node nào – **không cần bảo trì**, **không quản lý node**, chỉ chạy container trên EKS.

### Data Volumes
Có thể gắn data volume vào EKS cluster. Cần khai báo manifest **StorageClass** trên cluster, dựa vào driver tương thích **CSI (Container Storage Interface)** – **từ khóa cần để ý trong đề**. Hỗ trợ:
- **Amazon EBS**;
- **Amazon EFS** – **loại storage class duy nhất chạy được với Fargate**;
- **Amazon FSx for Lustre**;
- **Amazon FSx for NetApp ONTAP**.

---

## 2. Phân tích & tóm tắt kiến thức

### ECS vs EKS

| | **Amazon ECS** | **Amazon EKS** |
|---|---|---|
| Công nghệ | Độc quyền AWS | **Kubernetes** mã nguồn mở |
| Đơn vị chạy | **Task** | **Pod** |
| Tính di động | Gắn với AWS | **Cloud-agnostic** (Azure, GCP, on-prem) |
| Launch | EC2 / Fargate | EC2 (managed/self-managed node) / Fargate |
| Use case | Container trên AWS đơn giản nhất | **Đã dùng Kubernetes**, multi-cloud, migrate K8s |

### Các loại node

| Loại | Ai quản lý | On-Demand/Spot | Ghi chú |
|---|---|---|---|
| **Managed Node Groups** | **AWS** (ASG do EKS quản lý) | ✅ / ✅ | Cân bằng giữa tiện & kiểm soát |
| **Self-Managed Nodes** | **Bạn** | ✅ / ✅ | Tùy biến tối đa; EKS Optimized AMI hoặc AMI riêng |
| **Fargate** | Không có node | – | Serverless, không bảo trì |

> 📝 Ghi chú: Hiện có thêm **EKS Auto Mode** (xem bài 207) – EKS tự tạo/quản lý node khi pod không vừa với node hiện có.

### Lưu trữ qua CSI driver

| Storage | Với Fargate? |
|---|---|
| **EBS** | ❌ |
| **EFS** | ✅ **duy nhất** |
| **FSx for Lustre** | ❌ |
| **FSx for NetApp ONTAP** | ❌ |

### 💡 Mẹo thi SAA
- **"Đã dùng Kubernetes on-prem / cloud khác, muốn managed trên AWS"** → **EKS**.
- Thấy chữ **"pod"** → Kubernetes / **EKS**.
- **EKS + Fargate + lưu trữ bền vững** → **EFS**.
- Khai báo storage → **StorageClass + CSI driver**.
