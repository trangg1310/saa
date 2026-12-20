# Bài 366 – High Availability cho một EC2 instance

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Bàn về kiến trúc giải pháp: làm một EC2 instance trở nên **highly available**. Mặc định EC2 launch trong **một AZ**, không thực sự HA, nhưng ta có thể thiết kế để HA. Có nhiều cách, tùy yêu cầu và lượng công việc muốn làm.

### Cách 1: Standby instance + CloudWatch + Lambda
- **EC2 public** chạy web server, gắn **Elastic IP** → người dùng truy cập website trực tiếp qua EIP.
- Muốn có **Standby EC2** phòng khi có sự cố → cần **failover** sang standby.
- Làm sao biết có sự cố? Phải có **giám sát**:
  - **CloudWatch Event**: ví dụ phát hiện instance **đang bị terminate**;
  - **CloudWatch Alarm**: ví dụ web server có **CPU 100%** → có thể EC2 hỏng → kích hoạt alarm.
- Từ alarm/event → kích hoạt **Lambda function**:
  - gọi API **start instance** standby nếu chưa chạy;
  - gọi API **gắn Elastic IP** vào standby instance.
- EIP **chỉ gắn được một instance tại một thời điểm** → tự tách khỏi instance cũ; instance cũ có thể terminate. Đã **failover**; người dùng vẫn giao tiếp qua EIP nên **không thấy gì**.

### Cách 2: Auto Scaling Group (min 1 / max 1 / desired 1, 2 AZ)
- ASG trải **hai AZ**, người dùng vẫn dùng **Elastic IP**.
- Cấu hình **min = 1, max = 1, desired = 1**, trên **2 AZ** → chỉ có **một EC2**, ví dụ ở AZ thứ nhất.
- **EC2 user data**: khi khởi động, **lấy và gắn Elastic IP** (tìm theo **tag**) bằng API call → người dùng truy cập được web server.
- Instance bị terminate/hỏng → ASG terminate nó và **tạo instance thay thế ở AZ khác** → instance mới chạy user data, **gắn EIP** → **failover**.
- **Không cần CloudWatch Alarm/Event** – ASG thấy một instance bị terminate thì tự tạo instance mới ở AZ khác. Với 1/1/1, **không bao giờ có hơn một instance** chạy cùng lúc.
- Vì EC2 gọi API trực tiếp để gắn EIP → cần **instance role** cho phép gọi API đó. Kết hợp **user data + instance role**.

### Cách 3: Instance có trạng thái với EBS volume
- Như trên, nhưng EC2 có **EBS volume** – ví dụ EC2 chạy **database**, muốn database HA. Mọi dữ liệu trên EBS, và **EBS bị khóa trong một AZ**.
- Instance bị terminate → ASG dùng **lifecycle hook (Terminate)** → script **tạo EBS snapshot** từ volume (kích hoạt ngay khi EC2 down, volume đã được giải phóng) và **gắn tag** phù hợp.
- ASG launch **instance thay thế** (cùng cấu hình) → **lifecycle hook (Launch)** → **tạo EBS volume từ snapshot** ở **đúng AZ** mới → **gắn vào instance** thay thế.
- **User data** gắn **Elastic IP**; cần **instance role** để các API call thành công.
- Kết hợp **user data + lifecycle hook**: snapshot rồi restore sang AZ khác → EC2 HA kèm EBS.

Khả năng là vô tận; nên xem một lần để hiểu các kiến trúc này. Cần thêm công sức, tùy biến hơn, nhưng **tự động hóa** đạt được nhiều điều.

---

## 2. Phân tích & tóm tắt kiến thức

### Ba mẫu kiến trúc

**1. Standby + giám sát**
```text
Users ─► Elastic IP ─► EC2 (primary)
CloudWatch Alarm/Event ─► Lambda ─► start Standby EC2 + associate EIP ─► EC2 (standby)
```

**2. ASG 1/1/1 trên 2 AZ**
```text
ASG (min1/max1/desired1, AZ-a + AZ-b)
EC2 khởi động ─► user data: tìm EIP theo tag ─► associate-address  (cần instance role)
Instance chết ─► ASG tạo instance mới ở AZ còn lại ─► tự gắn lại EIP
```

**3. ASG + EBS (stateful)**
```text
Terminate lifecycle hook ─► snapshot EBS (gắn tag)
Launch lifecycle hook    ─► create volume từ snapshot trong AZ mới ─► attach
User data                ─► associate EIP          (instance role cho mọi API call)
```

### So sánh

| Mẫu | Giám sát | Dữ liệu | Độ phức tạp |
|---|---|---|---|
| Standby + Lambda | **CloudWatch** | Stateless | Trung bình |
| **ASG 1/1/1** | **ASG health check** | Stateless | Thấp |
| ASG + EBS + lifecycle hooks | ASG | **Stateful (EBS)** | Cao |

### Thành phần then chốt

| Thành phần | Vai trò |
|---|---|
| **Elastic IP** | Địa chỉ cố định – chỉ gắn **1 instance/lần** |
| **ASG min=max=desired=1, multi-AZ** | Luôn đúng 1 instance, tự thay ở AZ khác |
| **User data** | Tự gắn EIP / volume khi boot |
| **Instance role** | Quyền gọi `ec2:AssociateAddress`, `CreateVolume`, `AttachVolume`… |
| **Lifecycle hooks** | Snapshot khi terminate, restore khi launch |

### 💡 Mẹo thi SAA
- **"Ứng dụng chỉ chạy được 1 instance (license/legacy), cần HA, IP cố định"** → **ASG min/max/desired = 1 trên nhiều AZ** + **EIP gắn bằng user data** + **instance role**.
- **"Chạy script trước khi instance bị terminate trong ASG"** → **lifecycle hook**.
- EBS **gắn với AZ** → chuyển AZ phải qua **snapshot**.
