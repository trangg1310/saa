# Bài 102 – Tổng quan Amazon Route 53

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Amazon Route 53** là DNS **sẵn sàng cao, mở rộng được, được quản lý hoàn toàn** và **authoritative**. *Authoritative* nghĩa là **bạn (khách hàng) có thể cập nhật DNS record** – toàn quyền kiểm soát DNS.

Ví dụ: client muốn truy cập EC2 qua `example.com`, nhưng EC2 chỉ có public IP. Ta ghi DNS record vào Route 53 trong một **hosted zone**. Khi client hỏi `example.com`, Route 53 trả lời "IP là **54.22.33.44**" → client kết nối trực tiếp tới EC2.

- Route 53 cũng là **Domain Registrar** – đăng ký tên miền như `example.com` (sẽ làm trong hands-on).
- Có khả năng **kiểm tra sức khỏe (health check)** tài nguyên.
- **Dịch vụ duy nhất của AWS cam kết SLA sẵn sàng 100%**.
- Tên **"53"**: là **port DNS truyền thống**.

### Records
Mỗi record định nghĩa cách định tuyến traffic tới domain, gồm:
- **Domain/subdomain name** – vd. `example.com`.
- **Record type** – vd. A hoặc AAAA.
- **Value** – vd. `12.34.56.78`.
- **Routing policy** – cách Route 53 trả lời truy vấn.
- **TTL** – thời gian record được **cache** tại DNS resolver.

**Các loại record:** **phải biết**: **A, AAAA, CNAME, NS**. Nâng cao (không cần cho thi): CAA, DS, MX, NAPTR, PTR, SOA, TXT, SPF, SRV.

### Các record cần biết
- **A**: ánh xạ hostname → **IPv4** (vd. `example.com` → `1.2.3.4`).
- **AAAA**: hostname → **IPv6**.
- **CNAME**: hostname → **hostname khác** (hostname đích có thể là A hoặc AAAA).
  - **Không tạo được CNAME cho đỉnh vùng (Zone Apex)** – tức top node của namespace. Ví dụ **không** tạo CNAME cho `example.com`, nhưng **được** cho `www.example.com` (sẽ học cách xử lý ở bài sau).
- **NS**: **Name Servers** của hosted zone – tên DNS hoặc IP của server có thể trả lời truy vấn DNS cho hosted zone → kiểm soát cách traffic được định tuyến tới domain.

### Hosted Zones
**Hosted zone** là **container chứa các record**, định nghĩa cách định tuyến traffic tới domain và subdomain. Có hai loại:
- **Public Hosted Zone**: khi mua public domain (vd. `mypublicdomain.com`) → tạo public hosted zone, trả lời truy vấn như "IP của `application1.mypublicdomainname.com` là gì?" **từ internet**.
- **Private Hosted Zone**: cho domain **không công khai**, chỉ **trong VPC** của bạn mới phân giải được – vd. `application1.company.internal`. Giống như URL nội bộ chỉ truy cập được trong mạng công ty.

**Chi phí:** mỗi hosted zone **$0.50/tháng** – Route 53 không miễn phí. Đăng ký tên miền tối thiểu **$12/năm**.

### Public vs Private hosted zone
- **Public**: trả lời truy vấn từ **client public** (trình duyệt hỏi `example.com` → trả IP).
- **Private**: sống trong **VPC**, định danh tài nguyên private bằng tên miền private. Ví dụ:
  - EC2 `webapp.example.internal`, EC2 `api.example.internal`, database `db.example.internal`.
  - EC2 thứ nhất hỏi `api.example.internal` → private hosted zone trả **private IP 10.0.0.10** → kết nối EC2 thứ hai.
  - EC2 thứ hai hỏi `db.example.internal` → private IP → kết nối database.
- Hoạt động giống nhau, chỉ khác: public cho phép **mọi người trên internet** truy vấn; private chỉ truy vấn được **từ tài nguyên private** (VPC).

---

## 2. Tóm tắt kiến thức

| Đặc điểm Route 53 | Giá trị |
|---|---|
| Loại | **Authoritative DNS**, managed |
| Registrar | ✅ |
| Health check | ✅ |
| SLA | **100%** (duy nhất trên AWS) |
| Giá | **$0.50/hosted zone/tháng**, domain từ **$12/năm** |

### Record types
| Record | Ánh xạ |
|---|---|
| **A** | Hostname → IPv4 |
| **AAAA** | Hostname → IPv6 |
| **CNAME** | Hostname → hostname (❌ **không dùng ở Zone Apex**) |
| **NS** | Name servers của hosted zone |

### Hosted zones
| Public | Private |
|---|---|
| Truy vấn từ **internet** | Chỉ trong **VPC** |
| `example.com` | `app.company.internal` |

### Mẹo thi SAA
- CNAME **không** dùng cho `example.com` (zone apex) → dùng **Alias** (bài 107).
- Tên miền nội bộ cho tài nguyên trong VPC → **Private hosted zone**.
