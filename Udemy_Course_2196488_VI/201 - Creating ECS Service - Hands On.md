# Bài 201 – Thực hành: Tạo ECS Service

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ tạo một **ECS service**, nhưng trước đó cần tạo **task definition**.

### Tạo Task Definition
Vào **Task definitions** → **Create new task definition**, đặt tên **nginxdemos-hello** – theo Docker image **nginxdemos/hello** trên **Docker Hub** mà ta dùng cho demo.

**Infrastructure requirements:** chạy trên **Fargate** hay **Amazon EC2 instances**? Fargate là compute serverless, giữ bật. Nếu bật thêm EC2 thì có thể chạy service trên EC2 instance của ta, nhưng để đơn giản ta chỉ dùng **AWS Fargate**.

- **OS/Architecture**: Linux.
- **Task size**: ví dụ **0.5** hoặc **1 vCPU**, có thể tới **16 vCPU**; memory có thể tới **120 GB**. Tất cả do Fargate cung cấp kiểu serverless. Để rẻ và đơn giản: **0.5 vCPU, 1 GB**.
- **Task role**: IAM role gán cho task nếu muốn **gọi API tới dịch vụ AWS**. Giờ không cần nên không đặt – nhưng điều này **cực kỳ quan trọng** nếu container cần dùng AWS.
- **Task execution role**: để mặc định; nếu **ecsTaskExecutionRole** chưa có thì ECS sẽ **tự tạo**.

**Container:**
- Name: **nginxdemos-hello**;
- Image URI: **nginxdemos/hello** → tự động **pull từ Docker Hub**; là **essential container**.
- **Port mappings**: map **port 80** sang port 80 của container. Có thể thêm port mapping khác.
- Các tùy chọn khác: giới hạn tài nguyên, biến môi trường (từ file hoặc nhập tay), logging… để mặc định.

**Storage**: Fargate có **ephemeral storage** (lưu trữ tạm), mặc định **21 GB** – để nguyên. **Create**. (Tôi thấy revision 2 vì đã tạo hai lần, bạn sẽ thấy revision 1.)

### Tạo Service
Vào **Clusters → DemoCluster → Services → Create**:
- **Task definition family**: nginxdemos-hello, revision mới nhất;
- **Service name**: để mặc định;
- **Compute configuration**: **capacity provider strategy** mặc định, dùng **Fargate**; platform version **LATEST**.
- **Deployment configuration**: **Replica** – số task trên cluster. Chọn **1 task** (nếu muốn 4 thì có 4 container). **AZ rebalancing** – tính năng ECS cân bằng lại khi một AZ có quá nhiều task – để nguyên.
- **Networking**: subnet mặc định; tạo **security group mới**, cho phép **HTTP từ mọi nơi** (để vào port 80 của nginx); **Public IP: bật**.
- **Load balancing**: bật, loại **Application Load Balancer**, nối tới port 80 của container nginx. Tạo ALB mới tên **DemoALBForECS**, **listener port 80**, **target group mới** tên **nginxdemosTG** port 80.
- Không động tới VPC Lattice, **service auto scaling**, volume. **Create**.

### Kiểm tra
Service **deploy thành công**: **1 desired, 1 running**, status **Active**. Service gắn với **target group** → target group gắn với **DemoALB** – ALB được tạo cùng service – và có **một IP** được đăng ký làm target: đó là IP của container.

ALB **Active**, copy **DNS name** dán vào tab mới → **trang chào của nginx**. Server address đúng bằng IP đã đăng ký – là **private IP**. Thử `/test`, URI thay đổi → nginx chạy như mong đợi.

Tab **Tasks**: một task đang chạy; bấm vào xem cấu hình, revision, nơi chạy, private IP, container, **logs** của nginx. Tab **Events** của service: task được khởi động → đăng ký vào target group → hoàn tất deployment → **steady state**.

### Scale bằng Fargate
**Update service** → desired tasks = **3** (ví dụ mỗi AZ một), còn lại giữ nguyên → **Update**. ECS chạy thêm 2 task trên **Fargate engine** – AWS tự provision tài nguyên cần thiết. Pending → Activating → **Running**, rất nhanh. Refresh trang nginx: **IP thay đổi mỗi lần** → ALB đang **phân phối tải** giữa các container. Đã thấy sức mạnh scale của ECS.

### Thu nhỏ để tiết kiệm
Update service → desired tasks = **0**: service vẫn còn nhưng không có container nào chạy. Và vào **Auto Scaling Group** của cluster, đảm bảo **desired capacity = 0** để không còn EC2 nào chạy. Kiểm tra task đã biến mất, xem Events để thấy ECS đã làm gì.

---

## 2. Phân tích & tóm tắt kiến thức

### Task definition trong lab

| Mục | Giá trị |
|---|---|
| Launch type | **Fargate** |
| Task size | 0.5 vCPU / 1 GB (tối đa 16 vCPU / 120 GB) |
| Task role | Không đặt (cần khi app gọi AWS API) |
| Task execution role | **ecsTaskExecutionRole** (tự tạo) |
| Image | `nginxdemos/hello` (Docker Hub) |
| Port mapping | 80 → 80 |
| Ephemeral storage | 21 GB (mặc định) |

### Task Role vs Task Execution Role

| | **Task Role** | **Task Execution Role** |
|---|---|---|
| Ai dùng | **Code trong container** | **ECS / Fargate agent** |
| Để làm gì | Gọi S3, DynamoDB, SQS… | **Pull image ECR**, **ghi log CloudWatch**, lấy secret (Secrets Manager/SSM) |

### Kiến trúc lab
```text
Internet → ALB (DemoALBForECS, :80) → Target group (nginxdemosTG, target type = IP)
                                          ├─ Task (Fargate) AZ-a
                                          ├─ Task (Fargate) AZ-b
                                          └─ Task (Fargate) AZ-c
```
> Với Fargate (network mode **awsvpc**), mỗi task có **ENI + private IP riêng**, nên target group dùng kiểu **IP**.

### 💡 Mẹo thi SAA
- Scale ECS service = đổi **desired count** (thủ công) hoặc **Service Auto Scaling** (bài 202).
- ALB tự cân bằng tải giữa các task; task mới tự đăng ký vào target group.
- Dọn dẹp: **desired = 0** cho service **và** ASG.
