# Bài 073 – Thực hành ALB (Phần 1)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Bước 1 – Khởi chạy 2 EC2 instance làm backend
Trước khi tạo load balancer cần có thứ để gửi traffic tới. **Launch instances** với số lượng **2**, tên **My First Instance**:
- **Amazon Linux 2**, **t2.micro**.
- **Proceed without a key pair** – không cần SSH (nếu cần thì dùng EC2 Instance Connect).
- Network: chọn security group có sẵn **launch-wizard-1** (cho phép HTTP và SSH).
- Storage mặc định.
- **Advanced details → User data**: dán script user data như các bài trước.

Launch → View all instances → đổi tên instance thứ hai thành **My Second Instance**.

Khi sẵn sàng: mở public IPv4 của instance 1 → **Hello World** (kèm IP riêng); instance 2 → **Hello World** với phần cuối khác. Hai instance, hai URL. Ta muốn **một URL duy nhất** truy cập cả hai và cân bằng tải → dùng **load balancer**.

### Bước 2 – Chọn loại load balancer
**Load Balancers → Create load balancer**:
- **Application Load Balancer**: cho lưu lượng **HTTP/HTTPS**.
- **Network Load Balancer**: **TCP, UDP, TLS over TCP** – dùng khi cần **hiệu năng cực cao**: **hàng triệu request/giây** với **độ trễ cực thấp**.
- **Gateway Load Balancer**: cho **bảo mật** – phát hiện xâm nhập (IDS), firewall… để **phân tích lưu lượng mạng**.
- **Classic Load Balancer**: sắp bị loại bỏ, có thể đã biến mất khi bạn xem → không bàn.

### Bước 3 – Cấu hình ALB
- Tên: **DemoALB**.
- **Scheme**: **Internet-facing**; **IP address type**: **IPv4**.
- **Network mapping**: chọn **tất cả AZ** để triển khai.
- **Security group**: tạo mới **demo-sg-load-balancer**, mô tả "Allow HTTP into ALB", inbound **HTTP từ Anywhere**, outbound giữ nguyên → Create. Quay lại, refresh, chọn security group này và **bỏ security group default**.
- **Listeners and routing**: listener **HTTP port 80** → chuyển tới **target group**.

### Bước 4 – Tạo Target Group
Target group đơn giản là **nhóm các EC2 instance**. **Create target group**:
- Target type: **Instances**.
- Tên: **demo-tg-alb**.
- Protocol **HTTP**, port **80** (chọn protocol khác sẽ thành target group cho loại LB khác), protocol version **HTTP1**.
- Health check: giữ mặc định → Next.
- **Register targets**: chọn cả 2 instance, port 80 → **Include as pending below** → **Create target group**.

Quay lại trang ALB, refresh, chọn **demo-tg-alb** cho listener port 80 → **Create load balancer**.

### Bước 5 – Kiểm tra
ALB ở trạng thái **Provisioning** → đợi sang **Active**. Copy **DNS name** → mở tab mới → **Hello World**. **Refresh liên tục**: IP hiển thị **thay đổi** → ALB đang **luân phiên** giữa 2 instance – bằng chứng load balancing đang hoạt động.

Vào target group → tab **Targets**: cả 2 đều **healthy** → ALB gửi traffic tới cả hai lần lượt.

### Bước 6 – Mô phỏng instance hỏng
**Stop** My First Instance → nó không phản hồi được nữa → sau khoảng **30 giây**, target group hiển thị instance đó **unused** (vì stopped). Refresh ALB → **chỉ còn phản hồi từ instance đang chạy**. Đó là sức mạnh của load balancer: **biết target nào healthy/unhealthy**.

**Start** lại instance → khởi động, chạy dịch vụ → target group: **initial** → **healthy**. Refresh ALB → lại thấy Hello World **từ cả 2 instance**.

---

## 2. Tóm tắt

| Thành phần | Cấu hình |
|---|---|
| Backend | 2 × EC2 t2.micro (Hello World qua user data) |
| ALB | DemoALB, internet-facing, IPv4, mọi AZ |
| SG của ALB | `demo-sg-load-balancer`: HTTP 80 từ 0.0.0.0/0 |
| Listener | HTTP:80 → `demo-tg-alb` |
| Target group | Instances, HTTP:80, health check mặc định |

### Trạng thái target
`initial` → `healthy` / `unhealthy` / `unused` (instance stopped) / `draining`

### Bài học
- ALB cung cấp **DNS name** duy nhất; traffic được phân phối kiểu **round robin**.
- Instance hỏng/dừng → **tự động loại** khỏi luồng traffic; hồi phục → **tự động thêm lại**.
