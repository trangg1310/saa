# Bài 199 – Amazon ECS (Elastic Container Service)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ nói về **Amazon ECS** và có cái nhìn tổng quan về mọi khía cạnh của nó.

### EC2 Launch Type
**ECS** là **Elastic Container Service**. Khi chạy Docker container trên AWS, bạn khởi chạy một **ECS Task** trên một **ECS Cluster**. ECS Cluster được tạo từ các "thứ" – với **EC2 Launch Type**, đó là các **EC2 instance**.

Khi dùng EC2 Launch Type, bạn **phải tự provision và bảo trì hạ tầng**. Cluster gồm nhiều EC2 instance, và chúng hơi đặc biệt: mỗi instance phải chạy **ECS Agent**. Agent này **đăng ký** EC2 instance vào dịch vụ ECS và vào cluster đã chỉ định.

Khi đã có, mỗi khi bạn khởi chạy ECS task, AWS sẽ **bắt đầu hoặc dừng container**: mỗi Docker container mới sẽ được **đặt (place)** phù hợp lên các EC2 instance theo thời gian. Bạn bắt đầu/dừng task và nó được đặt tự động. Tóm lại: với EC2 Launch Type, container được đặt lên EC2 mà **ta provision trước**.

### Fargate Launch Type
Loại thứ hai là **Fargate Launch Type**. Vẫn chạy Docker container trên AWS nhưng lần này bạn **không provision hạ tầng** – **không có EC2 nào để quản lý**. Tất cả là **serverless** (ta không quản lý server, nhưng dĩ nhiên phía sau vẫn có server).

Với Fargate, ta chỉ tạo **task definition** để định nghĩa ECS task. AWS chạy task cho ta dựa trên **lượng CPU và RAM** cần. Muốn chạy container mới, đơn giản là nó được chạy, ta không biết chạy ở đâu và không có EC2 nào được tạo trong account. Hơi giống phép màu. Muốn **scale**: chỉ cần **tăng số task**, không phải quản lý EC2 nữa.

**Đề thi rất thích bảo bạn dùng Fargate** vì nó serverless và dễ quản lý hơn nhiều so với EC2 Launch Type.

### IAM Role cho ECS
**EC2 Instance Profile** (chỉ có ý nghĩa với **EC2 Launch Type**): dùng **bởi ECS Agent**. Agent dùng instance profile để:
- Gọi API tới **dịch vụ ECS** (đăng ký instance);
- Gọi **CloudWatch Logs** để gửi log container;
- Gọi **ECR** để **pull Docker image**;
- Tham chiếu dữ liệu nhạy cảm trong **Secrets Manager** hoặc **SSM Parameter Store**.

**ECS Task Role** (dùng cho **cả EC2 Launch Type và Fargate**): mỗi task có thể có **role riêng**. Ví dụ Task A có **Task A Role**, hai task B dùng **Task B Role**. Vì sao khác nhau? Vì mỗi role cho phép task truy cập dịch vụ khác nhau: Task A Role cho phép gọi **S3**, Task B Role cho phép gọi **DynamoDB**. Task Role được định nghĩa trong **task definition**.

→ Nhớ kỹ **khác biệt giữa EC2 Instance Profile Role và ECS Task Role**.

### Tích hợp Load Balancer
Có nhiều ECS task chạy trong cluster (EC2 hay Fargate đều được), và ta muốn **expose** chúng dưới dạng endpoint **HTTP/HTTPS**. Đặt **Application Load Balancer** phía trước: người dùng vào ALB, phía sau là các ECS task.
- **ALB**: được hỗ trợ, đáp ứng hầu hết use case – **lựa chọn tốt**.
- **NLB**: chỉ khuyến nghị cho **throughput/hiệu năng rất cao**, hoặc khi dùng với **AWS PrivateLink** (học sau).
- **Classic Load Balancer**: dùng được nhưng **không khuyến nghị** – không có tính năng nâng cao và **không gắn được với Fargate**. ALB thì dĩ nhiên chạy được với Fargate.

### Lưu trữ bền vững (Data Volumes)
Cần **Data Volume**, có nhiều loại nhưng đáng chú ý là **EFS**. Có ECS cluster gồm cả EC2 instance và Fargate. Muốn **mount một file system vào ECS task** để chia sẻ dữ liệu → dùng **Amazon EFS**, vì là network file system nên **tương thích cả EC2 và Fargate**, mount trực tiếp vào task. Task chạy ở **bất kỳ AZ nào** gắn với EFS sẽ **chia sẻ cùng dữ liệu**, và có thể giao tiếp với nhau qua file system nếu muốn.

**Combo tối thượng**: **Fargate** để chạy ECS task kiểu serverless + **Amazon EFS** để lưu trữ bền vững – vì EFS cũng serverless, không quản lý server, trả theo mức dùng.

Use case EFS + ECS: **lưu trữ dùng chung, bền vững, multi-AZ** cho container.

---

## 2. Phân tích & tóm tắt kiến thức

### EC2 Launch Type vs Fargate

| | **EC2 Launch Type** | **Fargate** |
|---|---|---|
| Hạ tầng | **Tự provision & bảo trì** EC2 | **Serverless**, không có EC2 trong account |
| Agent | Mỗi EC2 chạy **ECS Agent** | Không cần |
| Scale | Scale **task** + scale **EC2** | Chỉ scale **số task** |
| Khai báo | Task definition + cluster EC2 | Task definition (CPU/RAM) |
| Đề thi ưu tiên | – | ✅ "ít quản lý nhất" |

### Hai loại IAM role (hay bị đánh đố)

| | **EC2 Instance Profile** | **ECS Task Role** |
|---|---|---|
| Áp dụng | Chỉ **EC2 Launch Type** | **EC2 & Fargate** |
| Ai dùng | **ECS Agent** | **Container/ứng dụng** trong task |
| Để làm gì | Đăng ký với ECS, gửi log CloudWatch, pull từ ECR, đọc Secrets Manager/SSM | Gọi dịch vụ AWS mà app cần (S3, DynamoDB…) |
| Khai báo ở | Launch template / instance | **Task definition** |

> 📝 Ghi chú: Ngoài hai role trên còn có **Task Execution Role** – role mà ECS dùng (đặc biệt với Fargate) để **pull image từ ECR, ghi log CloudWatch, lấy secret**. Bài 201 sẽ thấy nó trong console.

### Load Balancer với ECS

| LB | Khi nào |
|---|---|
| **ALB** | Mặc định, HTTP/HTTPS, hỗ trợ Fargate, dynamic port mapping |
| **NLB** | Throughput/hiệu năng rất cao, hoặc **PrivateLink** |
| CLB | Không khuyến nghị, **không dùng với Fargate** |

### Lưu trữ
- **EFS** = volume dùng chung, **multi-AZ**, chạy với **cả EC2 và Fargate**.
- 📝 Fargate còn có **ephemeral storage** tạm (mặc định 20–21 GiB); không bền vững.
- ⚠️ **S3 không mount được** làm file system cho ECS task.

### 💡 Mẹo thi SAA
- "Chạy container, **không muốn quản lý server**" → **ECS on Fargate**.
- "Mỗi container cần **quyền khác nhau** tới S3/DynamoDB" → **ECS Task Role** riêng cho từng task definition.
- "Container cần **chia sẻ dữ liệu bền vững giữa các AZ**" → **EFS**.
