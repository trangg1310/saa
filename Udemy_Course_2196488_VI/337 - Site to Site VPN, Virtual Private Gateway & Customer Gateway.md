# Bài 337 – Site-to-Site VPN, Virtual Private Gateway & Customer Gateway

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Nói về **Site-to-Site VPN**. Ta có VPC, và cũng có hạ tầng trong **data center công ty**, muốn **kết nối AWS với data center** bằng **kết nối riêng tư**.

- Có **Customer Gateway** ở phía công ty và **VPN Gateway** ở phía VPC.
- Thiết lập **qua Internet công cộng** một **kết nối Site-to-Site VPN riêng tư**. Là VPN nên **được mã hóa**, nhưng **đi qua Internet công cộng**.
- Nhờ đó đã **liên kết mạng VPC** với **mạng data center**.

### Hai thành phần
**Virtual Private Gateway (VGW):**
- **VPN concentrator** ở **phía AWS** của kết nối VPN.
- Được **tạo và gắn vào VPC** muốn tạo kết nối Site-to-Site VPN.
- Có thể tùy chỉnh **ASN**.

**Customer Gateway (CGW):**
- **Phần mềm hoặc thiết bị vật lý** ở **phía bạn** (data center) của kết nối VPN.
- Có danh sách thiết bị đã được AWS kiểm thử.

### Customer Gateway dùng IP nào? (có thể ra đề)
- Nếu CGW **public**: có **IP public định tuyến được trên Internet** → dùng IP này để kết nối VGW–CGW.
- Nếu CGW **private** (có IP private): thường nằm **sau thiết bị NAT** bật **NAT-T (NAT Traversal)** → dùng **IP public của thiết bị NAT** làm IP cho CGW.

### Câu hỏi thứ hai có thể ra đề
Dù đã thiết lập, Site-to-Site VPN **không hoạt động** cho tới khi **bật Route Propagation** cho **Virtual Private Gateway** trong **route table** của các subnet.

### Câu hỏi thứ ba
Muốn **ping EC2 từ on-premises**, phải **bật giao thức ICMP** ở **inbound của security group** – nếu không sẽ không chạy. Đây thuần là câu hỏi SG, nhưng đề trộn với Site-to-Site VPN nên dễ gây nhầm.

### AWS VPN CloudHub
VPC có VGW, và **nhiều mạng khách hàng / nhiều data center**, mỗi nơi có **customer gateway** riêng.
- CloudHub cung cấp **giao tiếp an toàn giữa tất cả các site** bằng **nhiều kết nối VPN**.
- Mô hình **hub-and-spoke chi phí thấp** cho kết nối mạng **chính hoặc phụ** giữa các địa điểm, **chỉ dùng VPN**.
- Thiết lập Site-to-Site VPN giữa mỗi CGW và **một VGW duy nhất** trong VPC → các mạng khách hàng **giao tiếp với nhau** qua kết nối VPN.
- Vì là VPN nên traffic **đi qua Internet công cộng** (được mã hóa).
- Cách thiết lập: tạo **nhiều kết nối Site-to-Site VPN trên cùng một VGW**, bật **dynamic routing**, cấu hình **route table**.

---

## 2. Phân tích & tóm tắt kiến thức

### Kiến trúc
```text
Corporate DC [Customer Gateway (CGW)] ══ IPsec VPN (qua Internet, mã hóa) ══ [Virtual Private Gateway (VGW)] ─ VPC
```

### Thành phần

| Thành phần | Vị trí | Ghi chú |
|---|---|---|
| **VGW** | Phía **AWS**, gắn vào VPC | VPN concentrator, ASN tùy chỉnh |
| **CGW** | Phía **on-prem** | Thiết bị/phần mềm; IP = public IP của CGW **hoặc** của **NAT device (NAT-T)** |
| **VPN connection** | Giữa VGW và CGW | 2 tunnel IPsec |

### Checklist (hay ra đề)
| Vấn đề | Giải pháp |
|---|---|
| CGW sau NAT | Dùng **public IP của NAT device**, bật **NAT-T** |
| VPN lên nhưng không có traffic | **Bật Route Propagation** cho VGW trong route table |
| Không ping được EC2 từ on-prem | Mở **ICMP inbound** trong **Security Group** |

### VPN CloudHub
```text
Site A [CGW] ═╗
Site B [CGW] ═╬══ VPN ══ VGW (1 cái) ── VPC
Site C [CGW] ═╝   (các site giao tiếp với nhau qua VGW, dynamic routing)
```

### 💡 Mẹo thi SAA
- **"Kết nối on-prem với VPC nhanh, mã hóa, qua Internet"** → **Site-to-Site VPN**.
- **"Nhiều chi nhánh giao tiếp với nhau qua VPN, chi phí thấp"** → **VPN CloudHub**.
