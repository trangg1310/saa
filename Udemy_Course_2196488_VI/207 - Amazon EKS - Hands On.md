# Bài 207 – Amazon EKS: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tôi muốn cho bạn thấy cách dùng EKS. **Không cần làm theo** – chỉ để bạn có ý niệm về cách nó hoạt động và được cấu hình; ta sẽ không dùng nó và có thể **tốn tiền**. Nếu muốn thì cứ làm theo.

### Tạo cluster
Vào **EKS console** → **Create cluster**. Có **Quick configuration** và **Custom configuration**; chọn Custom để xem hết tùy chọn.

**EKS Auto Mode** – tính năng mới, ta sẽ dùng: khi một **pod** (tương tự task) **không vừa với các node hiện có**, EKS **tự tạo node mới** → hạ tầng do EKS quản lý.

- Tên: **DemoEKSCluster**.
- **Cluster IAM role** – rất quan trọng: chưa có thì bấm **Create recommended role**. Để dùng Auto Mode, role cần thêm các managed policy: vào **Add permissions → Attach policies**, tìm EKS và gắn **Block Storage, Cluster Policy, Compute Policy, Load Balancing, Networking**. Refresh → hết lỗi.
- **Kubernetes version**: mặc định; **Standard support**; không cần tier scaling cao hơn.
- **Node pools** của Auto Mode: **general-purpose** và **system**.
- **Node IAM role**: role để node đăng ký với cluster. Tạo role đề xuất **AmazonEKSAutoNodeRole** với policy mặc định.
- **Cluster access**: cho phép **cluster administrator access** cho IAM principal của mình.
- Encryption: bỏ qua. **Zonal shift** (dịch chuyển traffic giữa các AZ khi một AZ có sự cố – tăng khả năng phục hồi thảm họa): tắt, có thể bật sau.

**Networking** – thú vị hơn: chọn **VPC** và **subnet** (3 public subnet); security group (không cần); IP family **IPv4**; **cluster endpoint access**: **Public**, **Public and private**, hoặc **Private** → chọn **Public and private**.

**Observability**: metric vào **CloudWatch**, hoặc **Prometheus**; network monitoring; **control plane logs** gửi vào **CloudWatch Logs**. Đều là thứ đặc thù Kubernetes.

**Add-ons**: rất nhiều, về DNS, SageMaker, EFS…, có cả **community add-ons** và **add-ons bên thứ ba từ Marketplace**. Review → **Create**. Nếu bạn là chuyên gia Kubernetes thì biết tự dựng cluster rất khó, nhưng nhờ AWS mọi thứ được quản lý và tạo sẵn phía sau.

### Khám phá cluster
- **Resources**: thấy tài nguyên Kubernetes – **pods, replica sets, deployments, stateful sets**… ngay trong UI EKS, rất tiện.
- **Compute**: thấy **node** – một **c6g.large** được tạo nhờ **Auto Mode** (instance khá lớn, tốn tiền). Đây là **built-in node pool** do Auto Mode quản lý.

### Tạo Node Group
Bên dưới có **Node groups** và **Fargate profiles**. Tạo node group – một tập EC2 do **Auto Scaling Group** quản lý:
- Tên **DemoNodeGroup**; **Create recommended role** → đặt tên **NodeGroupRoleEKS**, 4 policy được gắn sẵn.
- Có thể dùng **launch template** (AMI, loại instance… – đã biết).
- Chọn **AMI type, capacity, instance types, disk size, min/max** của ASG, **warm pool**, **node repair** khi có sự cố.
- Chọn subnet → Create.

Sau một lúc, **2 node** xuất hiện trong node group. Vào EC2 console: có instance c6g.large (node của Auto Mode) và **2 t3.medium**. Ở **Auto Scaling Groups**, thấy ASG được **EKS tạo** với cấu hình vừa làm → EKS đang quản lý node group.

**Fargate profiles**: tương tự, định nghĩa cách chạy pod **trực tiếp trên Fargate** do EKS quản lý (không làm).

### Add-ons lưu trữ
**Get more add-ons** → có **Amazon EBS CSI driver** và **Amazon EFS CSI driver**. Thêm chúng cho phép dùng **EBS volume** hoặc **EFS file system** trong cluster – điều quan trọng cần biết.

### Xóa
Phải **xóa node group trước**, rồi mới **xóa cluster**.

---

## 2. Phân tích & tóm tắt kiến thức

### Các cách cung cấp compute cho EKS

| Cách | Mô tả |
|---|---|
| **EKS Auto Mode** | EKS **tự tạo/quản lý node** khi pod không vừa (node pools: general-purpose, system) |
| **Managed Node Group** | EKS tạo **ASG** với cấu hình bạn chọn (AMI, instance type, min/max…) |
| **Self-managed nodes** | Bạn tự dựng ASG & đăng ký node |
| **Fargate profile** | Pod chạy **serverless** trên Fargate |

### IAM role cần có

| Role | Mục đích |
|---|---|
| **Cluster role** | Control plane EKS gọi dịch vụ AWS (Auto Mode cần thêm Compute/Block Storage/LB/Networking policy) |
| **Node role** (vd `AmazonEKSAutoNodeRole`, `NodeGroupRoleEKS`) | Node đăng ký vào cluster, pull image ECR… |

### Cluster endpoint access

| Chế độ | Ý nghĩa |
|---|---|
| Public | API server truy cập từ Internet |
| **Public and private** | Từ Internet + từ trong VPC |
| Private | Chỉ từ trong VPC |

### 💡 Mẹo thi SAA
- Dùng **EBS/EFS** trong EKS → cài **EBS CSI driver / EFS CSI driver** (add-on).
- Muốn EKS **tự quản lý node** → **Auto Mode** hoặc **Managed Node Group**; không muốn node → **Fargate**.
- Dọn dẹp: **node group trước, cluster sau**.
