# Bài 332 – VPC Peering: Thực hành

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Peering hai VPC: **DemoVPC** và **default VPC** (tạo cùng account).

### Chứng minh chưa kết nối
- Launch EC2 trong **default VPC** (key pair DemoKeyPair dù không cần, SG `launch-wizard-2` có SSH) → đặt tên **DefaultVPCInstance**.
- **BastionHost** (DemoVPC) chạy website "hello world". Private IPv4: DefaultVPCInstance `172.31.36.159`, BastionHost `10.0.0.72` – thấy rõ ở **VPC khác nhau**.
- Trong BastionHost: `curl 10.0.0.72:80` → "hello world" – OK.
- Trong DefaultVPCInstance: `curl 10.0.0.72` → **timeout**. Không có đường kết nối giữa hai VPC – vì thế mới gọi là **Virtual Private Cloud**: **cô lập về mạng**.

### Tạo peering connection
**Peering connections → Create**, tên **DemoPeeringConnection**:
- **Requester**: DemoVPC;
- **Accepter**: VPC khác – cùng account (có thể account khác), cùng region (có thể region khác) → **default VPC**. CIDR hai bên **không overlap** → tạo được.

Trạng thái **Pending acceptance**. Vì cả hai VPC trong account mình, ta **tự Accept** (nếu account khác thì họ có thể từ chối). Thông báo: muốn gửi/nhận traffic qua peering, **phải thêm route** tới VPC peer trong route table. `curl` vẫn chưa chạy.

### Sửa route table
1. **PublicRouteTable** (DemoVPC) → **Edit routes**: destination = **CIDR của default VPC** (copy từ trang VPC, `172.31.0.0/16`) → target **Peering Connection → DemoPeeringConnection** → Save. `curl` vẫn chưa chạy.
2. **Main route table của default VPC** → thêm route **`10.0.0.0/16`** (CIDR DemoVPC) → **peering connection** → Save.

Giờ route **hai chiều** → `curl` lại → "**hello world**". Peering đã hoạt động.

---

## 2. Phân tích & tóm tắt kiến thức

### Route sau khi peering

**DemoVPC – PublicRouteTable**
| Destination | Target |
|---|---|
| 10.0.0.0/16 | local |
| 0.0.0.0/0 | igw-… |
| **172.31.0.0/16** | **pcx-… (DemoPeeringConnection)** |

**Default VPC – Main route table**
| Destination | Target |
|---|---|
| 172.31.0.0/16 | local |
| 0.0.0.0/0 | igw-… |
| **10.0.0.0/16** | **pcx-…** |

### Các bước
```text
1. Create peering (requester → accepter)
2. Accept (bên accepter)
3. Route ở VPC A: CIDR_B → pcx
4. Route ở VPC B: CIDR_A → pcx
5. SG cho phép traffic từ CIDR/SG bên kia
```
