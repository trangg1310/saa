# Bài 327 – NAT Gateway: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

NAT instance đã stop/terminate → không còn Internet: `curl example.com` không chạy. Sửa bằng **NAT Gateway**.

### Blackhole route
Refresh **PrivateRouteTable**: route tới ENI của NAT instance có trạng thái **Blackhole** – route **không còn hiệu lực** vì NAT instance đã dừng, nên route không dẫn tới đâu. Đây cũng là lý do nên dùng **dịch vụ managed** thay vì NAT instance.

### Tạo NAT Gateway
**Create NAT gateway**, tên **DemoNATGW**:
- **Subnet**: để HA cần nhiều subnet, nhưng giờ bắt đầu với **PublicSubnetA**.
- **Connectivity type**: **Public**.
- **Allocate Elastic IP** → đã cấp.
- **Create NAT gateway**.

### Sửa route
Trong lúc tạo, sửa **PrivateRouteTable → Edit routes**: xóa route blackhole, thay bằng **`0.0.0.0/0` → NAT Gateway → DemoNATGW** → Save. Giờ có hai route active, không còn blackhole.

NAT Gateway mất ít thời gian để chuyển từ **Pending** sang **Available**.

### Kiểm tra
Quay lại EC2 private (vẫn đang kết nối): **`curl google.com`** → chạy; **`ping google.com`** → chạy. NAT Gateway hoạt động và EC2 gửi traffic qua nó. **Không phải** cấu hình **security group rule** hay nhiều thứ – chỉ tạo NAT Gateway trong subnet và sửa route table. Instance trong private subnet có Internet → ví dụ chạy **`sudo yum update`** cập nhật OS **mà không phải biến instance thành public**.

### HA
Ta tạo **một** NAT Gateway ở **một AZ**; có thể tạo **NAT Gateway thứ hai ở AZ khác** và sửa route table để **HA**. Không làm trong bài, nhưng nhớ kiến trúc trước: muốn **HA**, cần **nhiều NAT Gateway** để chịu được thảm họa ảnh hưởng **cả một AZ**.

---

## 2. Phân tích & tóm tắt kiến thức

### Các bước
```text
1. Create NAT gateway: subnet = PublicSubnetA, Connectivity = Public, Allocate EIP
2. PrivateRouteTable: 0.0.0.0/0 → nat-xxx (thay route blackhole)
3. Đợi state = Available
4. EC2 private: curl / ping / yum update OK
```

### Trạng thái route

| State | Ý nghĩa |
|---|---|
| **Active** | Target hoạt động |
| **Blackhole** | Target không còn (NAT instance dừng, NAT GW bị xóa…) → traffic bị **drop** |

### Connectivity type

| Type | Dùng cho |
|---|---|
| **Public** | Ra **Internet** (cần EIP, đặt ở public subnet) |
| **Private** | NAT sang **VPC/on-prem khác** (qua TGW/VGW), không ra Internet |

### 💡 Mẹo thi SAA
- **Route blackhole** = target bị xóa/dừng.
- NAT Gateway **không cần SG**; chỉ cần **route** + **IGW**.
