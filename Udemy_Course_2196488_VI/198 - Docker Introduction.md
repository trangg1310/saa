# Bài 198 – Giới thiệu Docker

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Chào mừng đến với section về **container**, nơi ta sẽ nói về **Docker, ECS và EKS**.

### Docker là gì
**Docker** là một nền tảng phát triển phần mềm để **triển khai ứng dụng**. Đó là công nghệ **container**: ứng dụng được **đóng gói vào container**, và các container này được **chuẩn hóa**, nên chạy được trên **bất kỳ hệ điều hành nào**.

Nghĩa là một khi ứng dụng đã được container hóa, nó **chạy giống hệt nhau bất kể chạy ở đâu**, trên máy nào:
- **Không có vấn đề tương thích**;
- Hành vi **dự đoán được** → bớt việc;
- **Dễ bảo trì và triển khai**;
- Chạy được với **mọi ngôn ngữ, mọi hệ điều hành, mọi công nghệ**.

**Use case của Docker:**
- **Kiến trúc microservice** – từ khóa nên nhớ;
- **Lift-and-shift** ứng dụng từ on-premises lên cloud;
- Và thực ra bất cứ khi nào bạn muốn chạy một container.

### Docker chạy trên hệ điều hành thế nào
Có một server – ở đây có thể là **EC2 instance**, nhưng server nào cũng được – chạy một **Docker agent**. Từ đó bạn khởi chạy các **Docker container**: container đầu tiên chứa ứng dụng **Java**, container thứ hai chứa ứng dụng **Node.js**… Một container có thể chạy **nhiều bản giống nhau**: nhiều container của cùng ứng dụng Java, nhiều container của cùng ứng dụng Node.js. Cũng có thể chạy **database** trong Docker, ví dụ MySQL. Docker rất linh hoạt; với server, tất cả chỉ là các Docker container.

### Lưu Docker image ở đâu
Trong **Docker Repository**. Có nhiều lựa chọn:
- **Docker Hub**: repository **công khai**, có **base image** cho nhiều công nghệ/hệ điều hành như Ubuntu, MySQL… Rất phổ biến.
- **Amazon ECR (Elastic Container Registry)**: cho tích hợp **riêng tư (private)**, lưu image riêng của bạn; ngoài ra có tùy chọn công khai là **Amazon ECR Public Gallery**.

### Docker khác máy ảo (VM) thế nào
Docker là một dạng công nghệ ảo hóa nhưng không hẳn (những người "thuần túy" sẽ đánh tôi nếu nói vậy). **Tài nguyên được chia sẻ với host** → chạy được **nhiều container trên một server**.

- **Kiến trúc VM**: Infrastructure → **Host OS** → **Hypervisor** → các **Guest OS** + ứng dụng. Đây chính là cách EC2 hoạt động: mỗi EC2 thực chất là một **máy ảo chạy trên hypervisor**. Nhờ vậy Amazon cung cấp nhiều EC2 cho nhiều khách hàng khác nhau, và các VM này **tách biệt**, **không chia sẻ tài nguyên**, **cô lập**.
- **Kiến trúc Docker**: Infrastructure → **Host OS** (lần này có thể là một EC2 instance) → **Docker Daemon** → rất nhiều container **nhẹ** chạy trên Docker Daemon. Container có thể **cùng tồn tại**: chia sẻ networking, chia sẻ một số dữ liệu… Nên "kém an toàn" hơn VM một chút, nhưng cho phép chạy **nhiều container hơn trên một server**. Đó là lý do ta rất thích Docker container.

### Bắt đầu với Docker
1. Viết **Dockerfile** – định nghĩa container trông thế nào: một **base image**, thêm vài file…
2. **Build** → thành **Docker image**.
3. **Push** image lên repository: **Docker Hub** (công khai) hoặc **Amazon ECR** (phiên bản repository của Amazon).
4. **Pull** image về từ repository.
5. **Run** image → nó trở thành **Docker container**, chạy code bạn đã build.

### Quản lý container trên AWS
- **Amazon ECS** (Elastic Container Service): nền tảng quản lý Docker **riêng của Amazon**. Sẽ học sâu.
- **Amazon EKS** (Elastic Kubernetes Service): phiên bản **Kubernetes được quản lý** của Amazon – Kubernetes là dự án **mã nguồn mở**. Sẽ xem nhanh.
- **AWS Fargate**: nền tảng **container serverless** của Amazon, hoạt động với **cả ECS và EKS**. Sẽ học sâu trong section này.
- **Amazon ECR**: lưu **container image**.

---

## 2. Phân tích & tóm tắt kiến thức

### Vòng đời Docker
```text
Dockerfile ──build──► Image ──push──► Repository (Docker Hub / Amazon ECR)
                                            │
                                          pull
                                            ▼
                                     Run ──► Container
```

### VM vs Container

| | **Virtual Machine (vd EC2)** | **Docker Container** |
|---|---|---|
| Tầng ảo hóa | **Hypervisor** | **Docker Daemon** |
| Hệ điều hành | Mỗi VM có **Guest OS** riêng | Dùng chung **Host OS** |
| Cô lập | **Mạnh** | Nhẹ hơn (chia sẻ kernel, network…) |
| Mật độ | Ít VM / server | **Nhiều container / server** |
| Khởi động | Chậm hơn | **Nhanh**, nhẹ |

### Các dịch vụ container trên AWS

| Dịch vụ | Vai trò |
|---|---|
| **ECS** | Orchestrator container **độc quyền AWS** |
| **EKS** | **Kubernetes** được quản lý (mã nguồn mở) |
| **Fargate** | **Serverless compute** cho container, dùng với ECS **và** EKS |
| **ECR** | **Registry** lưu Docker image (private + public) |

### 💡 Mẹo thi SAA
- **"Microservices"**, **"lift-and-shift"**, **"chạy giống nhau ở mọi môi trường"** → container / Docker.
- **"Không muốn quản lý server cho container"** → **Fargate**.
- **"Lưu Docker image"** → **ECR**.
