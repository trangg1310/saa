# Bài 316 – Tổng quan VPC

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Tạo VPC đầu tiên trên AWS. **VPC = Virtual Private Cloud**.

- Có thể có **nhiều VPC trong một region**: tối đa **5 VPC/region** – là **soft limit**, tăng được.
- Số **CIDR mỗi VPC**: **5**.
- Với mỗi CIDR: **nhỏ nhất `/28`** (ít nhất **16 IP**), **lớn nhất `/16`** (tối đa **65.536 IP**).
- Vì VPC là tài nguyên private, **chỉ cho phép dải IPv4 private** (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`).

**Chọn dải cho VPC thế nào?** Nguyên tắc: gán gì cũng được, nhưng phải đảm bảo CIDR của VPC **không trùng (overlap)** với VPC khác, mạng khác hay **mạng công ty** – vì nếu muốn **kết nối chúng với nhau**, dải IP không được chồng lấn.

Cuối phần thực hành, ta sẽ có một VPC đơn giản trong một region.

---

## 2. Phân tích & tóm tắt kiến thức

### Giới hạn VPC

| Thuộc tính | Giá trị |
|---|---|
| VPC / region | **5** (soft limit) |
| CIDR / VPC | **5** |
| Kích thước CIDR | **/28 (16 IP) → /16 (65.536 IP)** |
| Dải cho phép | **Chỉ IPv4 private** (RFC 1918) |

### 💡 Mẹo thi SAA
- **CIDR không được trùng** với VPC khác / on-prem nếu định **peering, VPN, Direct Connect, Transit Gateway**.
- VPC lớn nhất **/16** – đề cho `/15` là sai.
