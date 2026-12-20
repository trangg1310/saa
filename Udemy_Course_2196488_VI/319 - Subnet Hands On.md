# Bài 319 – Subnet: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Vào **Subnets**: có 3 subnet thuộc VPC cũ. **Lọc view theo VPC** (Select a VPC → DemoVPC) để bớt nhiễu → 0 subnet.

**Create subnet** → chọn **DemoVPC**, rồi tạo:
1. **PublicSubnetA** – AZ **eu-central-1a**, CIDR **`10.0.0.0/24`**. Public subnet nên **không cần nhiều IP** – thường dành cho **load balancer** hay hạ tầng hướng ra ngoài → subnet nhỏ là tốt. `/24` = 256 địa chỉ, `.0` đến `.255`.
2. **PublicSubnetB** – AZ **eu-central-1b**, CIDR **`10.0.1.0/24`** (dải tiếp theo sau `.0.255`), từ `10.0.1.0` đến `10.0.1.255`.
3. **PrivateSubnetA** – AZ **eu-central-1a**, CIDR **`10.0.16.0/20`** – **lớn hơn**: **4.096** IP, từ `10.0.16.0` đến `10.0.31.255`.
4. **PrivateSubnetB** – AZ **eu-central-1b**, CIDR **`10.0.32.0/20`** (dải logic tiếp theo).

Tạo cả 4 → **thành công** vì không có IP chồng lấn.

Cột IP khả dụng: **251** (cho /24) và **4.091** (cho /20) – nhớ **5 IP dành riêng**: số IP = kích thước CIDR − 5.

Subnet trải trên **2 AZ** (1a, 1b) để có **high availability** khi đặt tài nguyên. Nhưng hiện tại ta **chưa làm gì** để phân biệt public và private – chúng **trông giống nhau**; sẽ làm ở các bài sau.

---

## 2. Phân tích & tóm tắt kiến thức

### Thiết kế subnet DemoVPC (10.0.0.0/16)

| Subnet | AZ | CIDR | Tổng IP | Khả dụng |
|---|---|---|---|---|
| **PublicSubnetA** | eu-central-1a | 10.0.0.0/24 | 256 | **251** |
| **PublicSubnetB** | eu-central-1b | 10.0.1.0/24 | 256 | **251** |
| **PrivateSubnetA** | eu-central-1a | 10.0.16.0/20 | 4.096 | **4.091** |
| **PrivateSubnetB** | eu-central-1b | 10.0.32.0/20 | 4.096 | **4.091** |

### Nguyên tắc thiết kế
- **Public subnet nhỏ** (ALB, NAT GW, bastion).
- **Private subnet lớn** (ứng dụng, database – nơi có nhiều tài nguyên).
- **Nhiều AZ** cho HA.
- **Không chồng lấn** CIDR.

### 💡 Ghi nhớ
- Tên "Public/Private" chỉ là **nhãn** – điều quyết định là **route table** (có route `0.0.0.0/0 → IGW` hay không), học ở bài 320–321.
