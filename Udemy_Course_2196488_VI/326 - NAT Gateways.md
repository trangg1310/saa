# Bài 326 – NAT Gateway

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Sau NAT instance, giờ xem **NAT Gateway** – **tốt hơn nhiều**.

### Đặc điểm
- **AWS quản lý** (managed) NAT, **bandwidth cao hơn**, **high availability**, **không phải quản trị**.
- Trả tiền **theo giờ sử dụng** và **bandwidth**.
- Được tạo trong **một AZ cụ thể**, dùng **Elastic IP**.
- **Không dùng được** cho EC2 trong **cùng subnet** – chỉ hữu ích khi truy cập **từ subnet khác**. → Tạo NAT Gateway ở **public subnet**, nối với instance ở **private subnet**.
- Đường đi: **private subnet → NAT Gateway → Internet Gateway** → **NAT Gateway không hoạt động nếu thiếu IGW**.
- Bandwidth **5 Gbps**, **tự scale lên 100 Gbps**.
- **Không cần quản lý security group** – không phải nghĩ port nào cần mở.

### Cách thiết lập
Instance private không có Internet. Tạo **NAT Gateway ở public subnet** – public subnet đã nối với IGW nên NAT Gateway có Internet. Rồi **sửa route của private subnet** để EC2 nối tới NAT Gateway.

### High Availability
- NAT Gateway **chỉ bền bỉ trong một AZ** – **dự phòng trong một AZ**; nếu **AZ sập**, cần **nhiều NAT Gateway ở nhiều AZ** để chịu lỗi.
- Tạo NAT Gateway thứ hai ở AZ thứ hai; mỗi AZ có traffic riêng **gói gọn trong AZ**. Nếu một AZ sập, AZ kia vẫn hoạt động nhờ NAT Gateway của nó.
- **Không cần nối chéo** các AZ qua route table, vì nếu một AZ sập thì EC2 trong AZ đó cũng không còn.

### NAT Gateway vs NAT Instance
- **Availability**: NAT GW **HA trong một AZ** (tạo nhiều cái ở nhiều AZ để HA đa AZ); NAT instance cần **script quản lý failover**.
- **Bandwidth**: NAT GW tới **100 Gbps**; NAT instance tùy **loại instance**.
- **Bảo trì**: NAT GW **AWS quản lý**; NAT instance **bạn quản lý** (phần mềm, bản vá OS…).
- **Chi phí**: NAT GW – **theo giờ + lượng data**; NAT instance – theo giờ EC2 (tùy loại/kích thước) + network.
- **Public IP**: cả hai có.
- **Security Group**: NAT GW **không dùng** – bớt một thứ quản lý; NAT instance phải cấu hình SG chặt, đúng port.
- **Bastion host**: NAT GW **không dùng làm bastion được**; NAT instance **thì được**.

---

## 2. Phân tích & tóm tắt kiến thức

### NAT Gateway vs NAT Instance (học thuộc)

| | **NAT Gateway** | **NAT Instance** |
|---|---|---|
| Quản lý | **AWS** | **Bạn** (OS, patch) |
| Availability | HA **trong 1 AZ** → tạo **mỗi AZ một cái** | Script failover tự viết |
| Bandwidth | **5 → 100 Gbps** tự scale | Theo instance type |
| Chi phí | Giờ + **GB xử lý** | Giờ EC2 + network |
| Public IP | **Elastic IP** | EIP / public IP |
| Private IP | ✅ | ✅ |
| **Security Group** | **Không** | **Phải quản lý** |
| Source/Dest check | – | **Phải tắt** |
| Làm **bastion host** | ❌ | ✅ |
| Cần IGW | ✅ | ✅ |

### Kiến trúc HA
```text
AZ-A: Private subnet A ─route 0.0.0.0/0─► NAT GW A (public subnet A) ─► IGW
AZ-B: Private subnet B ─route 0.0.0.0/0─► NAT GW B (public subnet B) ─► IGW
(mỗi AZ một route table private riêng)
```

### 💡 Mẹo thi SAA
- **"Private subnet cần Internet outbound, ít quản lý, HA"** → **NAT Gateway mỗi AZ**.
- NAT Gateway **không dùng được cho instance cùng subnet**.
- **Chi phí NAT Gateway cao** khi truyền nhiều dữ liệu tới S3/DynamoDB → dùng **Gateway VPC Endpoint** (bài 333).
