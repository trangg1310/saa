# Bài 325 – NAT Instance: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tạo **NAT instance** để cho private subnet có Internet.

### Launch NAT instance
- **Launch instance**, tên **NAT Instance**. Tìm AMI: **Browse more AMIs** → tìm "**NAT**" → **Community AMIs** → chọn AMI NAT của **AWS**, kiến trúc **x86_64**, ngày phát hành mới (vd "amzn-ami-vpc-nat-2018…" phát hành 2022). NAT instance đã gần như deprecated nên chọn cái nào cũng được.
- t2.micro, key pair **DemoKeyPair**.
- **Security group mới** **NATInstanceSG**:
  - **SSH** từ mọi nơi;
  - **HTTP** từ CIDR **`10.0.0.0/16`** (VPC);
  - **HTTPS** từ cùng CIDR.
- Network: **DemoVPC**, subnet **PublicSubnetA** → Launch.

### Tắt Source/Destination Check
Instance → **Networking → Change source/destination check** → **Stop** (tắt). Vì NAT instance phải **nhận và gửi traffic khi source hay destination không phải chính nó**. Rất quan trọng. (AWS dường như đã tự nhận ra ta dùng nó làm NAT.)

### Kiểm tra trước
SSH vào private instance qua bastion (EC2 Instance Connect vào bastion, rồi `ssh -i DemoKeyPair.pem ec2-user@<private-IP>`). **`ping google.com`** → không có trả lời.

### Sửa route của private subnet
**PrivateRouteTable → Edit routes**: thêm **`0.0.0.0/0` → Instance → NAT Instance** → Save. Nghĩa là: mọi EC2 trong subnet gắn với route table này, khi gửi traffic ra Internet, **đi qua NAT instance**.

### Mở ICMP
`ping google.com` vẫn chưa được → phải mở **ICMP** trên SG của NAT instance: **Edit inbound rules → All ICMP – IPv4** từ CIDR VPC → Save.

Ping lại → **có kết quả**. **`curl google.com`** → trả về HTML; `curl example.com` dễ đọc hơn. Có **ping (ICMP), HTTP, HTTPS**.

→ Đã cho instance trong private subnet **truy cập Internet mà không lộ chúng ra Internet** – instance private **vẫn không có public IP**, vẫn cần bastion để vào.

### Dọn dẹp
Bài sau dùng **NAT Gateway** – tốt hơn nhiều. **Stop hoặc terminate** NAT instance.

---

## 2. Phân tích & tóm tắt kiến thức

### NATInstanceSG

| Inbound | Source |
|---|---|
| SSH 22 | 0.0.0.0/0 (demo) |
| HTTP 80 | **10.0.0.0/16** |
| HTTPS 443 | **10.0.0.0/16** |
| All ICMP-IPv4 | **10.0.0.0/16** (để ping) |

### PrivateRouteTable
| Destination | Target |
|---|---|
| 10.0.0.0/16 | local |
| **0.0.0.0/0** | **eni / i-xxx (NAT instance)** |

### 💡 Ghi nhớ
- Ba bước bắt buộc: **public subnet + EIP/public IP**, **tắt source/dest check**, **route private → NAT instance**.
- Phải tự mở **SG** cho từng loại traffic (kể cả ICMP) – điểm bất tiện so với NAT Gateway.
