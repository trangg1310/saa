# Bài 345 – Egress-only Internet Gateway

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Egress-only Internet Gateway** – **chỉ dùng cho traffic IPv6**, tương tự **NAT Gateway** nhưng cho IPv6. **NAT Gateway cho IPv4**, **Egress-only IGW cho IPv6**.

### Chức năng
- Cho phép instance trong VPC **kết nối outbound qua IPv6**, đồng thời **ngăn Internet khởi tạo kết nối IPv6** vào instance.
- Phải **cập nhật route table**.

### Ví dụ
- EC2 trong **public subnet**: truy cập Internet qua **IGW**, và Internet cũng **khởi tạo được kết nối** tới instance qua IPv6 (vì nối IGW, ở public subnet). Ta không muốn vậy – chỉ muốn **outbound**.
- EC2 trong **private subnet** (không có IGW → subnet private) → tạo **Egress-only IGW** → EC2 private **truy cập Internet qua IPv6**, nhưng **Internet không khởi tạo được kết nối** tới EC2.

### Tổng kết định tuyến IPv6
VPC có IPv6, public subnet và private subnet, cả hai có IPv4 và IPv6.

**Public subnet** – web server truy cập Internet qua IPv4 và IPv6 bằng **IGW**. Route table:
- Local IPv4 → **local**; local IPv6 → **local** (trong CIDR của VPC);
- **`0.0.0.0/0`** (mọi IPv4) → **IGW**;
- **`::/0`** (mọi IPv6) → **IGW**.

**Private subnet** – server có private IPv4 và IPv6; muốn ra Internet nhưng không bị truy cập:
- IPv4 → **NAT Gateway** → IGW → Internet;
- IPv6 → **Egress-only IGW** → Internet.
Route table:
- Hai dòng local như trên;
- **`0.0.0.0/0`** → **NAT Gateway ID**;
- **`::/0`** → **Egress-only Internet Gateway**.

Nắm được điều này là hiểu chính xác khác biệt giữa **Internet Gateway**, **NAT Gateway** và **Egress-only Internet Gateway**.

---

## 2. Phân tích & tóm tắt kiến thức

### Route table mẫu

**Public subnet**
| Destination | Target |
|---|---|
| 10.0.0.0/16 | local |
| 2001:db8:1234:1a00::/56 | local |
| **0.0.0.0/0** | **igw-…** |
| **::/0** | **igw-…** |

**Private subnet**
| Destination | Target |
|---|---|
| 10.0.0.0/16 | local |
| 2001:db8:1234:1a00::/56 | local |
| **0.0.0.0/0** | **nat-…** |
| **::/0** | **eigw-…** |

### So sánh ba gateway

| | **Internet Gateway** | **NAT Gateway** | **Egress-only IGW** |
|---|---|---|---|
| IP | IPv4 + IPv6 | **IPv4** | **IPv6** |
| Hướng | **Hai chiều** | **Chỉ outbound** | **Chỉ outbound** |
| Đặt ở | Gắn VPC | Public subnet (zonal) / VPC (regional) | Gắn VPC |
| Giá | Miễn phí | $/giờ + $/GB | Miễn phí (chỉ data transfer) |

### 💡 Mẹo thi SAA
- **"Instance chỉ ra Internet bằng IPv6, không cho Internet vào"** → **Egress-only Internet Gateway** (không phải NAT Gateway).
