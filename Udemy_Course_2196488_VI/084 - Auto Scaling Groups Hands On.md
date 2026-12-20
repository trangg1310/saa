# Bài 084 – Thực hành Auto Scaling Groups

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Trước tiên **terminate mọi instance** để có 0 instance đang chạy.

### Bước 1 – Tạo ASG và Launch Template
**Auto Scaling Groups → Create Auto Scaling group**, tên **DemoASG**. Cần tham chiếu một **launch template** → tạo mới:
- Tên **MyDemoTemplate**, kèm mô tả.
- **AMI**: Quick Start → **Amazon Linux 2**, x86, free tier.
- **Instance type**: **t2.micro** (free tier).
- **Key pair**: **EC2 Tutorial**.
- Launch template định nghĩa **cách các EC2 trong ASG được khởi chạy** – tùy chọn rất giống khi tạo EC2 đơn lẻ.
- **Subnet**: **không** đưa vào launch template.
- **Security group**: chọn có sẵn **launch-wizard-1**.
- Storage: 8 GB gp2.
- **Advanced details → User data**: dán toàn bộ user data cũ → mọi EC2 trong ASG đều chạy web server.
- **Create launch template**.

Quay lại, refresh, chọn **MyDemoTemplate version 1** → Next.

### Bước 2 – Instance launch options
- **Instance type requirements**: có thể **ghi đè** launch template và chỉ định rất chi tiết loại instance (tùy chọn nâng cao) → bấm **Reset to launch template** → chỉ dùng t2.micro.
- **Network**: VPC, chọn **nhiều AZ** để khởi chạy.
- **AZ distribution**: **Balanced best effort** → instance trải đều qua 3 AZ.

### Bước 3 – Tích hợp load balancer
- **Attach to an existing load balancer** → chọn từ **load balancer target groups** → **demo-tg-alb** (đã tạo trước) → mọi instance của ASG gắn vào load balancer qua target group này.
- Không dùng **VPC Lattice**, không dùng **zonal shift**.
- **Health checks**: bật **EC2 health checks** và **Elastic Load Balancing health checks** → load balancer cũng kiểm tra sức khỏe EC2, ASG có thể terminate instance unhealthy.

### Bước 4 – Kích thước & các thiết lập khác
- **Desired = Min = Max = 1** (scaling xem sau).
- Không cấu hình automatic scaling (xem sau), **Instance maintenance policy: No policy**, additional capacity: default, không đổi additional settings.
- Không notification, không tag → Review → **Create Auto Scaling group**.

### Quan sát
- Chi tiết ASG: desired/min/max và launch template.
- Tab **Activity** → **Activity history**: refresh thấy "**Launching a new EC2 instance**" – vì ASG đang có 0 mà cần 1 → tăng số instance để khớp **desired capacity**.
- Tab **Instance management**: 1 EC2 do ASG tạo; trong **EC2 Instances** thấy đang running/initializing.
- **Target groups → demo-tg-alb → Targets**: instance đang được **đăng ký** vào ALB; lúc đầu **unhealthy** vì đang bootstrap, sau đó **healthy**.
- Refresh ALB → **Hello World** → mọi thứ hoạt động: instance do ASG tạo, đăng ký vào target group gắn với ALB.

**Lưu ý xử lý lỗi:** nếu instance **không bao giờ healthy**, vì đã cấu hình ASG terminate instance unhealthy, bạn sẽ thấy instance **bị terminate và tạo mới liên tục** (trong activity history). Nguyên nhân: EC2 **cấu hình sai** – lỗi **security group** hoặc **script user data**. Hãy kiểm tra trước khi hỏi trên Q&A.

### Scale out thủ công
**Edit** ASG: **desired = 2**, đồng thời tăng **max capacity** → Update. Activity history: "**Launching a new EC2 instance**… do desired capacity đổi từ 1 lên 2". Instance thứ 2 được tạo, đăng ký vào target group, **healthy**. Refresh ALB → thấy **2 IP** luân phiên.

### Scale in thủ công
Đặt lại **desired = 1** → Update. ASG: "bạn có 2 nhưng chỉ cần 1" → chọn một instance để **terminate** (activity ghi rõ do thay đổi cấu hình), **hủy đăng ký** khỏi target group → còn 1 instance.

---

## 2. Tóm tắt

| Bước | Cấu hình |
|---|---|
| Launch template | Amazon Linux 2, t2.micro, key pair, SG launch-wizard-1, user data (không có subnet) |
| Network | Nhiều AZ, **Balanced best effort** |
| Load balancing | Attach vào target group **demo-tg-alb** |
| Health checks | **EC2 + ELB** |
| Capacity | Desired/Min/Max = 1 |

### Bài học
- ASG luôn cố gắng đưa số instance về **desired capacity**.
- **Activity history** = nơi xem lý do launch/terminate.
- Instance bị tạo/xóa liên tục → kiểm tra **security group** & **user data**.
- Instance tự động **đăng ký/hủy đăng ký** khỏi target group.
