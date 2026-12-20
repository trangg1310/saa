# Bài 346 – Egress-only Internet Gateway: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Trong VPC, bên trái có **Egress-only Internet Gateways** → **Create**, tên **DemoEIGW**, gắn vào **DemoVPC** → Create. Đã tạo và **đã gắn** vào VPC.

Để hoạt động, phải **sửa route table** – cho **private subnet** (không có nghĩa với public subnet). **PrivateRouteTable → Edit routes** → thêm **`::/0`** (mọi IPv6) → **Egress Only Internet Gateway → DemoEIGW** → Save.

Xong: EC2 trong private subnet **truy cập Internet qua IPv6** nhưng **không bị truy cập** từ ngoài. Demo rất đơn giản.

---

## 2. Phân tích & tóm tắt kiến thức

### Các bước
```text
1. Create Egress-only IGW → Attach DemoVPC (gắn ngay khi tạo)
2. PrivateRouteTable: ::/0 → eigw-xxx
3. Instance private cần IPv6 (subnet có IPv6 CIDR)
```

### CLI
```bash
aws ec2 create-egress-only-internet-gateway --vpc-id vpc-xxx
aws ec2 create-route --route-table-id rtb-private \
  --destination-ipv6-cidr-block ::/0 --egress-only-internet-gateway-id eigw-xxx
```
