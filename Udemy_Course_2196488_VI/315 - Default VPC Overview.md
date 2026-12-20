# Bài 315 – Tổng quan Default VPC

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Xem nhanh **default VPC** – VPC được tạo sẵn cùng account.

### Đặc điểm
- Mọi AWS account mới đều có **default VPC** để dùng ngay.
- EC2 mới được **launch vào default VPC** nếu không chỉ định subnet.
- Default VPC **có sẵn kết nối Internet** → EC2 truy cập được Internet; mỗi EC2 có **public IPv4** → vì thế ta SSH được ngay khi tạo instance.
- EC2 có **public và private IPv4 DNS name**.

Lý do có default VPC: nếu không có, người mới dùng cloud sẽ rất khó bắt đầu. Nhưng **best practice**: nếu hiểu chút về mạng, hãy **tự tạo VPC** cho account production thay vì dùng default VPC.

### Khám phá trong console
- **VPC**: một VPC không tên, gọi là **default VPC**. Có **IPv4 CIDR block** – tính bằng website: `/16` → 2 octet cuối đổi tới `.255.255` → **65.536 IP**. Chỉ một CIDR, không IPv6, chưa bật flow logs, không tag. Có **main route table**, **main network ACL**.
- **Subnets**: có **3 subnet** thuộc default VPC, **mỗi subnet một AZ khác nhau** – để có kiến trúc **high availability** nếu cần. Mỗi subnet có IPv4 CIDR riêng; ví dụ một subnet có **4.096** host, nhưng console ghi **4.091** IP khả dụng – **thiếu 5 IP**, sẽ tìm hiểu sau.
- Mỗi subnet có **route table** và **network ACL**. Là **default subnet**, bật **auto-assign public IPv4** → mọi EC2 tạo trong subnet này có public IPv4.
- **Network ACL** của subnet: cho phép **mọi traffic, mọi protocol, từ mọi nơi** cả inbound lẫn outbound → mọi thứ trong subnet có kết nối mạng.
- **Route table** (main): giúp **định tuyến traffic** trong VPC. Có hai route; một route gửi **mọi traffic ra ngoài CIDR** tới **Internet Gateway**.
- **Internet Gateway**: **gắn vào VPC**, cho EC2 trong VPC **truy cập Internet** – đó là lý do EC2 có Internet.
- **Subnet association**: main route table **không gắn tường minh** với subnet nào, nhưng **gắn ngầm định** vì các subnet chưa có route table riêng.

Trong section này ta sẽ **tự tạo lại VPC** để hiểu chính xác VPC, subnet, route table, internet gateway… được tạo nên từ gì.

---

## 2. Phân tích & tóm tắt kiến thức

### Default VPC trong một bảng

| Thành phần | Mặc định |
|---|---|
| CIDR | **172.31.0.0/16** (65.536 IP) |
| Subnet | **1 subnet / AZ**, mỗi cái **/20** (4.096 IP, **4.091 khả dụng**) |
| Auto-assign public IPv4 | **Bật** |
| Internet Gateway | **Có**, đã gắn |
| Main route table | `172.31.0.0/16 → local`, **`0.0.0.0/0 → IGW`** |
| Default NACL | **Allow all** inbound & outbound |
| DNS | Public + private DNS name |

### 💡 Mẹo thi SAA
- **Default VPC = mọi subnet là public** (có route tới IGW + auto public IP).
- Best practice production: **tạo VPC riêng**, tách public/private subnet.
- Mỗi subnet mất **5 IP** dành riêng (bài 318).
