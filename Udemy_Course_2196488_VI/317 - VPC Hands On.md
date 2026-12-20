# Bài 317 – VPC: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tạo VPC đầu tiên. Có thể dùng **VPC Wizard**, nhưng như vậy mất ý nghĩa học → tạo **từng thứ một**.

- **VPC → Create VPC**, name tag **DemoVPC**.
- **IPv4 CIDR block**: `10.0.0.0/16` – hợp lệ. Tính ra: IP đầu `10.0.0.0`, IP cuối `10.0.255.255`, khoảng 65.000 IP. Nếu chọn **`/15`** sẽ **không được** vì quá lớn – **`/16` là giới hạn**.
- **IPv6 CIDR**: chưa gán (xem sau).
- **Tenancy**: **Default** (phần cứng dùng chung) hoặc **Dedicated** (phần cứng riêng – **rất đắt**). Định nghĩa cách EC2 được launch trong VPC → chọn **Default**.
- **Create VPC**.

VPC đã tạo: **1 IPv4 CIDR**, 0 IPv6 CIDR; đã có sẵn **main route table** và **main network ACL** – một số thứ được tạo phía sau khi tạo VPC.

**Thêm CIDR:** hộp thoại tạo chỉ cho một CIDR, nhưng **Actions → Edit CIDRs** có thể thêm IPv4 CIDR khác, ví dụ `10.1.0.0/16` (dải tiếp theo) → Save. Có thể thêm IPv6 CIDR. Tối đa **5 IPv4 CIDR** mỗi VPC. Để đơn giản, ta giữ **một CIDR**.

---

## 2. Phân tích & tóm tắt kiến thức

### Cấu hình DemoVPC

| Mục | Giá trị |
|---|---|
| Name | DemoVPC |
| IPv4 CIDR | **10.0.0.0/16** |
| IPv6 | Không |
| Tenancy | **Default** (Dedicated = đắt) |
| Tạo sẵn | **Main route table**, **Main NACL** |

### CLI tương đương
```bash
aws ec2 create-vpc --cidr-block 10.0.0.0/16 \
  --tag-specifications 'ResourceType=vpc,Tags=[{Key=Name,Value=DemoVPC}]'
aws ec2 associate-vpc-cidr-block --vpc-id vpc-xxx --cidr-block 10.1.0.0/16   # thêm CIDR thứ 2
```

### 💡 Mẹo thi SAA
- **Tenancy Dedicated** ở cấp VPC → mọi instance trong VPC chạy trên phần cứng riêng (đắt).
- Có thể **thêm CIDR** sau khi tạo VPC (tối đa 5).
