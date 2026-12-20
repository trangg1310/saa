# Bài 052 – Thực hành Elastic Network Interfaces (ENI)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Khởi chạy 2 instance
Launch instance: Amazon Linux 2, t2.micro, key pair bất kỳ, network dùng security group có sẵn **launch-wizard-1**, số lượng **2** → Launch.

Mỗi instance, tab **Networking** → **Network interfaces**: mỗi cái có **một network interface** với **Interface ID** (ENI ID). Mỗi interface có **public IPv4**, **private IPv4** và **private IPv4 DNS**.

Menu trái **Network & Security → Network Interfaces**: thấy 2 ENI, mỗi cái gắn với một EC2 instance – trạng thái **in-use**, liên kết với các instance ID khác nhau.

### Tạo ENI mới
**Create network interface**:
- Description: `demo ENI`.
- **Subnet**: ENI gắn với một AZ cụ thể → chọn đúng AZ của các instance (vd. **us-east-2a**).
- **Private IPv4**: **Auto-assign** (hoặc tự chọn IP trong subnet).
- Gắn **security group**.
- Create → ENI `demo ENI` ở trạng thái **available**. Về cơ bản ta đã tạo một **private IPv4 phụ (secondary)**.

### Gắn ENI vào instance
Chọn ENI → **Actions → Attach** → chọn một instance → Attach. Refresh instance → tab Networking: instance có **2 network interface**:
- ENI chính: public IPv4 + private IPv4.
- `demo ENI`: thêm một **private IPv4 thứ hai**.

**Vì sao làm vậy?** Ta kiểm soát được ENI này: có thể **chuyển nó từ instance này sang instance khác**. Giả sử 2 instance chạy cùng ứng dụng và được truy cập qua private IPv4 → chuyển ENI là cách **failover mạng nhanh và dễ** giữa hai instance.

### Demo failover
- Chọn `demo ENI` → **Detach**. Nếu gặp lỗi, dùng **Actions → Detach → Force detachment**.
- Sau khi gỡ: **Actions → Attach** → chọn **instance còn lại** → Attach.
- Refresh: instance đầu chỉ còn **1** network interface, instance kia có **2** → `demo ENI` đã chuyển sang instance khác.

Đây là tính năng nâng cao, nên tự luyện thêm.

### Terminate instance – điều gì xảy ra với ENI?
Có 3 ENI: 2 tạo cùng instance, 1 tạo thủ công. Terminate 2 instance:
- **ENI tạo thủ công (demo ENI) được giữ lại**.
- **2 ENI tạo cùng instance tự động bị xóa**.

Tự tạo ENI giúp **kiểm soát tốt hơn private IPv4 và mạng** – hữu ích cho các trường hợp nâng cao. ENI **không tốn tiền**, có thể giữ lại hoặc xóa.

---

## 2. Tóm tắt kiến thức

| Hành động | Kết quả |
|---|---|
| Tạo instance | Tự tạo **primary ENI (eth0)** |
| Create network interface | ENI độc lập, trạng thái **available**, gắn với **subnet/AZ** |
| Attach | Instance có thêm **secondary private IPv4** |
| Detach → Attach sang instance khác | **Failover** private IP |
| Terminate instance | ENI tạo **cùng instance** bị **xóa**; ENI tạo **thủ công** được **giữ** |

### Ghi nhớ
- Primary ENI **có Delete on termination = true** theo mặc định; ENI tự tạo thì không bị xóa theo instance.
- Chỉ attach được ENI vào instance **cùng AZ**.
- ENI **miễn phí** (nhưng public IPv4/Elastic IP gắn vào thì tính phí).
