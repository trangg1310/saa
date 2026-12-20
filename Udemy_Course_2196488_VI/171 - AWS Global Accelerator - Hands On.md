# Bài 171 – Thực hành AWS Global Accelerator

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Cần hạ tầng ở **2 Region** để Global Accelerator hữu ích.

### Tạo accelerator
- Tên **Demo**, accelerator type **Standard**, IP address type **IPv4**.
- **Listeners**: protocol **TCP**, port **80** (gửi HTTP tới instance).
  - **Client affinity**: có muốn cùng client luôn tới cùng backend không – **None** hoặc **Source IP** → để **None**.
- **Endpoint groups** (mỗi group là một Region): chọn **us-east-1**, thêm group **eu-west-1** (giảng viên chọn nhầm us-west-1, sửa sau).
  - Global Accelerator là **dịch vụ global** – góc trên hiển thị "Global", không chọn Region.
  - Có thể cấu hình **port overrides** và **health checks** (chưa cần).
- **Endpoints**: chưa có → tạo accelerator trước, thêm endpoint sau.

### Tạo EC2 ở 2 Region
- **us-east-1**: launch instance `Demo Accelerator`, Amazon Linux mới nhất, **t3.micro**, không key pair, security group mới cho phép **HTTP từ internet**. **User data** in "Hello World from <hostname> in **us-east-1**" để biết Region.
- **eu-west-1**: tương tự, user data in "… **eu-west-1**".
- Đợi chạy → mở IP: "Hello World from … us-east-1" và "… eu-west-1".

### Gán endpoint
- Trong listener: sửa endpoint group sai (us-west-1) – **xóa**, thêm đúng **eu-west-1**.
- **Add endpoints**: lựa chọn **Application Load Balancer, Network Load Balancer, EC2 instance, Elastic IP address** → chọn **EC2 instance** tương ứng. **Weight** dùng khi có nhiều endpoint để phân phối traffic.
- Làm tương tự cho **us-east-1**.

### Health checks
Endpoint báo lỗi health check → cấu hình cho từng endpoint group: protocol **HTTP**, path **`/`**, port **80**, interval **10 giây**, threshold **2** → khoảng 20 giây để healthy. Ngoài ra phải đợi trạng thái accelerator chuyển **Deployed** thì health check mới pass.

### Kiểm tra
Accelerator có **2 IP tĩnh**.
- Mở một IP → tới instance **eu-west-1** (gần giảng viên nhất). Refresh mãi vẫn vậy; IP thứ hai cũng eu-west-1.
- Dùng **VPN** sang **Mỹ** → refresh → **us-east-1** (cả 2 IP).
- Tắt VPN → lại **eu-west-1**.
→ Global Accelerator định tuyến tới **endpoint gần nhất**.

### Dọn dẹp
- **Disable** accelerator → khi đã disable thì **Delete**.
- **Terminate** EC2 ở **cả hai Region**.

---

## 2. Tóm tắt

| Thành phần | Cấu hình |
|---|---|
| Accelerator | Standard, IPv4 → **2 static Anycast IP** |
| Listener | **TCP:80**, client affinity None/Source IP |
| Endpoint groups | **us-east-1**, **eu-west-1** (mỗi Region 1 group) |
| Endpoints | **ALB / NLB / EC2 / EIP**, có **weight** |
| Health check | HTTP `/` :80, 10s, threshold 2 |

### Ghi nhớ
- Global Accelerator là **global service**.
- Phải **Disable trước khi Delete** accelerator.
