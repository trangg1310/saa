# Bài 200 – Thực hành: Tạo ECS Cluster

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Cùng xem Amazon ECS và tạo cluster đầu tiên. Bên trái chọn **Clusters** → **Create cluster**. Tên cluster tùy ý, ví dụ **DemoCluster**.

### Infrastructure – cách lấy capacity
Có vài lựa chọn:
- **Fargate only**: serverless – không phải nghĩ về server, AWS cung cấp cho bạn.
- **Fargate and Managed Instances**: vẫn có Fargate, nhưng **AWS còn quản lý EC2 instance phía sau** cho bạn.
- **Fargate and Self-managed instances**: cách cũ – bạn tự quản lý EC2, phải tạo Auto Scaling Group, chọn loại AMI, loại EC2… AWS hiện đang cố đưa người dùng **rời xa self-managed instances**.

**Với Managed Instances**, cần tạo **instance profile**: **Create new instance profile** → use case ECS → **EC2 Role for ECS Managed Instances** → Next → tên **ecsInstanceRole** → Create role (tôi đã có role này nên dùng luôn). Rồi tạo **infrastructure role** mới: chọn **Infrastructure for ECS Managed Instances** → Next → tạo role, rồi chọn nó.

**Instance selection:**
- **ECS default**: ECS tự chọn instance dựa trên yêu cầu của task definition và service – cho production thì gần như cần thiết.
- **Custom**: chọn theo thuộc tính **vCPU** và **memory** (min/max). Nâng cao hơn; muốn ép một loại instance cụ thể thì dùng **Allowed instance types**, ví dụ chỉ **t3.micro**. Rất hay vì AWS quản lý instance cho bạn.

### Ta dùng Self-managed instances (để khớp các bài sau)
Để tương thích với các bài giảng tiếp theo (đều rất giống), ta chọn **self-managed instances**:
- Tạo **Auto Scaling Group mới**, **On-Demand**;
- Instance type **t3.micro**;
- EC2 instance role: role mặc định;
- **Maximum = 2**; không cần SSH;
- Root EBS volume tối thiểu **30 GB**;
- Network để mặc định → **Create**.

Trong lúc tạo, vào **EC2 → Auto Scaling Groups**: có ASG tên **Infra-ECS-Cluster...** được **chính ECS cluster tạo ra**, desired 0, min 0, max 5 (lúc quay), trải trên **3 AZ** → ECS task có thể chạy trên 3 AZ.

### Khám phá cluster
Cluster đã tạo xong. Vào DemoCluster: **Services 0**, **Tasks 0**. Tab **Infrastructure** thú vị hơn – có **3 capacity provider**:
1. **FARGATE**: chạy Fargate task trên cluster;
2. **FARGATE_SPOT**: chạy Fargate task ở chế độ **Spot**;
3. **ASG provider**: chạy task trên EC2 qua ASG này – đang **managed scaling**, size hiện là 0.

Thử đổi **desired capacity** của ASG thành **1**: một EC2 instance được tạo, và khi tạo xong nó **tự đăng ký vào DemoCluster** – xuất hiện ở mục **Container instances**. Khi tạo ECS task, nó có thể chạy trên **Fargate**, **Fargate Spot**, hoặc trên **container instance** thuộc ASG.

Refresh: instance **In service**. Quay lại ECS cluster: nó đã được đăng ký làm **container instance**, đang chạy 0 task, có **1024 CPU** và **982 memory** khả dụng – đây là capacity của instance; ta có thể chạy task lên đó tới khi hết capacity.

Vậy ta đã có ECS cluster, thấy được 3 capacity provider và container instance. Bài sau sẽ chạy service đầu tiên.

---

## 2. Phân tích & tóm tắt kiến thức

### Các lựa chọn hạ tầng khi tạo cluster

| Lựa chọn | Ai quản lý EC2 | Ghi chú |
|---|---|---|
| **Fargate only** | Không có EC2 | Serverless hoàn toàn |
| **Fargate + Managed Instances** | **AWS** | Cần *instance profile* + *infrastructure role*; chọn instance theo vCPU/memory hoặc ép loại (vd t3.micro) |
| **Fargate + Self-managed instances** | **Bạn** (ASG, AMI, loại EC2) | Cách cũ, AWS đang khuyến khích bỏ |

### Capacity Provider trong cluster lab

| Capacity provider | Chạy task trên |
|---|---|
| **FARGATE** | Fargate on-demand |
| **FARGATE_SPOT** | Fargate giá Spot (rẻ, có thể bị thu hồi) |
| **ASG provider** | EC2 container instances trong ASG (managed scaling) |

### Container instance
- EC2 chạy **ECS Agent** → tự **đăng ký** vào cluster.
- Capacity được tính theo **CPU units** (1 vCPU = **1024**) và **memory (MiB)**.

### 💡 Mẹo thi SAA
- **Fargate Spot** = chạy task container rẻ hơn, chịu được gián đoạn.
- ECS cluster dùng EC2 → nên dùng **Capacity Provider gắn ASG** (bài 202).
- Dọn dẹp: đặt ASG desired = 0 để không tốn tiền EC2.
