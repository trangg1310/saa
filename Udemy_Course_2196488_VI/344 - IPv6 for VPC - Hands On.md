# Bài 344 – IPv6 cho VPC: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

### Thêm IPv6 CIDR cho VPC
**DemoVPC → Actions → Edit CIDRs → Add new IPv6 CIDR**: dùng **Amazon-provided IPv6 CIDR block** hoặc CIDR do mình sở hữu (BYOIP). Chọn của AWS, **network border group** `eu-central-1` → **Select CIDR** → đã gắn IPv6 CIDR.

### Gán IPv6 cho subnet
**Subnets → PublicSubnetA → Actions → Edit IPv6 CIDRs** → gán một IPv6 CIDR (ví dụ hậu tố `00`) → Save. Rồi **Edit subnet settings → Enable auto-assign IPv6 address**. (Làm cho một subnet; thực tế nên làm cho tất cả.)

### Gán IPv6 cho EC2
**BastionHost → Actions → Networking → Manage IP addresses**: eth0 chưa có IPv6 → **Assign new IP address** (auto-assign) → Save → BastionHost **có IPv6**.

### SSH bằng IPv6
Nếu máy bạn có IPv6: sửa **SG** của instance – ngoài `0.0.0.0/0` (IPv4), thêm **SSH từ Anywhere-IPv6 (`::/0`)** → SSH vào BastionHost bằng **địa chỉ IPv6**. IPv6 chưa phổ biến ở mọi nhà mạng: kiểm tra bằng website **test-ipv6.com**. Nếu không có IPv6, không làm gì được – phải đợi nhà mạng nâng cấp. (Tôi có nên kết nối được bằng IPv6.)

### Route table
**PublicRouteTable → Routes**: có **route mới tự thêm**: **IPv6 CIDR của VPC → local** → các EC2 có IPv6 **giao tiếp với nhau bằng IPv6** trong VPC; traffic trong CIDR **ở lại nội bộ**, không ra Internet.

### Lưu ý IPv4
Subnet còn **248 IPv4** khả dụng. Dù có rất nhiều IPv6, nếu **dùng hết IPv4** trong subnet thì phải **gán thêm CIDR IPv4** cho subnet mới tạo tiếp EC2 được – vì **mọi EC2 đều có IPv4**.

---

## 2. Phân tích & tóm tắt kiến thức

### Các bước bật IPv6
```text
1. VPC: Add IPv6 CIDR (Amazon-provided /56 hoặc BYOIP)
2. Subnet: Edit IPv6 CIDRs (gán /64) + Enable auto-assign IPv6
3. EC2: Manage IP addresses → Assign IPv6 (hoặc auto khi launch)
4. SG/NACL: thêm rule cho ::/0
5. Route table: ::/0 → IGW (public) hoặc → Egress-only IGW (private)
   (route local cho IPv6 CIDR được thêm tự động)
```

### Kích thước CIDR IPv6

| Đối tượng | Kích thước |
|---|---|
| VPC | **/56** (Amazon-provided) |
| Subnet | **/64** |
