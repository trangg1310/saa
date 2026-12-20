# Bài 321 – Internet Gateway & Route Table: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Bước 1: Xác nhận EC2 chưa có Internet
**Launch instance**: Amazon Linux 2, t2.micro, không key pair. **Network settings → Edit**: chọn **DemoVPC**, subnet **PublicSubnetA** (251 IP). Setting **Auto-assign public IP** đang **Disabled** – khác với subnet mặc định (Enabled).

**Bật auto-assign public IPv4 cho public subnet:** **Subnets → PublicSubnetA → Actions → Edit subnet settings → Enable auto-assign public IPv4** → Save. Làm tương tự cho **PublicSubnetB**. Refresh trang launch, chọn DemoVPC + PublicSubnetA → giờ **auto-assign = Enable** theo mặc định.

Tạo **security group mới** với rule **SSH port 22** → Launch. Instance đang chạy, **có public IPv4**, nhưng **không có Internet**: thử **EC2 Instance Connect** → **lỗi kết nối** dù đã mở SSH → cấu hình mạng chưa đúng.

### Bước 2: Tạo Internet Gateway
VPC → **Internet Gateways**: chưa có IGW cho DemoVPC (bỏ filter thì thấy IGW đã gắn vào default VPC). **Create internet gateway** **DemoIGW** → trạng thái **Detached** → **Attach to VPC** → **DemoVPC**.

Thử EC2 Instance Connect lại → **vẫn lỗi**. Có IGW nhưng **chưa có route** → phải sửa route table.

### Bước 3: Route table
**Main route table** mặc định được gắn với **subnet không có route table tường minh** – hiện gắn với cả 4 subnet. Tôi thích **gắn tường minh** hơn nên tạo hai route table:
- **PublicRouteTable** (DemoVPC) → **Edit subnet associations**: thêm **PublicSubnetA, PublicSubnetB**.
- **PrivateRouteTable** (DemoVPC) → gắn **PrivateSubnetA, PrivateSubnetB**.
→ Main route table giờ **không còn subnet nào** gắn – tốt hơn.

**Sửa route của PublicRouteTable** (EC2 nằm trong public subnet):
- Route có sẵn: **`10.0.0.0/16 → local`** – mọi IP trong VPC (CIDR của VPC) được định tuyến **nội bộ**.
- **Add route**: **`0.0.0.0/0` → Internet Gateway → DemoIGW**. Nghĩa là: IP cục bộ trong CIDR → route local; **mọi IP khác** (gồm IP public) → gửi tới **IGW**. Save.

### Bước 4: Kiểm tra
EC2 Instance Connect → **vào được instance**, có Internet: **`ping google.com`** → nhận dữ liệu từ Google. Đã cho **public subnet** có Internet qua **public route table**. Chưa biết cách cho **private instance** có Internet – sẽ học ở các bài sau.

---

## 2. Phân tích & tóm tắt kiến thức

### Route table sau thực hành

**PublicRouteTable** (gắn PublicSubnetA, B)
| Destination | Target |
|---|---|
| 10.0.0.0/16 | **local** |
| **0.0.0.0/0** | **igw-xxx (DemoIGW)** |

**PrivateRouteTable** (gắn PrivateSubnetA, B)
| Destination | Target |
|---|---|
| 10.0.0.0/16 | **local** |

### Checklist để subnet thành public
```text
1. Tạo IGW + Attach vào VPC
2. Route table có 0.0.0.0/0 → IGW
3. Gắn route table với subnet
4. Bật auto-assign public IPv4 (hoặc dùng Elastic IP)
5. SG/NACL cho phép traffic
```

### 💡 Mẹo thi SAA
- Route **local** luôn có sẵn, **không xóa được**.
- Subnet không gắn route table tường minh → dùng **main route table**.
- Best practice: **route table riêng** cho public và private, gắn tường minh.
