# Bài 077 – Gateway Load Balancer (GWLB)

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

**Gateway Load Balancer (GWLB)** là loại load balancer mới nhất, dùng để **triển khai, mở rộng và quản lý một fleet các thiết bị mạng ảo của bên thứ ba (third-party network virtual appliances)** trên AWS.

Dùng GWLB khi muốn **toàn bộ lưu lượng mạng đi qua**:
- **Firewall** của bạn,
- **Hệ thống phát hiện và ngăn chặn xâm nhập (IDPS)**,
- Hệ thống **kiểm tra gói tin sâu (Deep Packet Inspection)**,
- Hoặc muốn **sửa payload** ở tầng mạng.

### Sơ đồ
Thông thường: users → **ALB** → ứng dụng – lưu lượng đi thẳng.

Nhưng nếu muốn **toàn bộ lưu lượng được kiểm tra trước** khi tới ứng dụng, bạn triển khai các **virtual appliance bên thứ ba** (vd. EC2 instance) mà mọi traffic phải đi qua. Trước đây rất phức tạp, giờ với GWLB thì đơn giản:
1. Tạo GWLB → phía sau, **route table trong VPC được cập nhật** (phần mạng nâng cao).
2. Mọi traffic của user **đi qua GWLB trước**.
3. GWLB **phân phối traffic** tới **target group gồm các virtual appliance**.
4. Appliance **phân tích** traffic (firewall, IDS…):
   - Không ổn → **drop** traffic.
   - Ổn → gửi **trả lại GWLB**.
5. GWLB **chuyển tiếp** traffic tới ứng dụng.

Với ứng dụng, mọi thứ **trong suốt**. Điều duy nhất xảy ra là toàn bộ traffic đã đi qua GWLB và các appliance để phân tích và có thể bị drop.

### Cách hoạt động
GWLB hoạt động ở **tầng thấp hơn** mọi load balancer khác: **Layer 3 – tầng mạng, gói tin IP**. Có hai chức năng:
- **Transparent Network Gateway**: một **điểm vào/ra duy nhất** cho mọi lưu lượng trong VPC.
- **Load Balancer**: **phân phối** lưu lượng tới tập virtual appliance trong target group.

Trong đề thi, thấy **giao thức GENEVE trên port 6081** → ngay lập tức là **Gateway Load Balancer**.

### Target group của GWLB
- **EC2 instances** – đăng ký theo **instance ID**.
- **IP addresses** – phải là **private IP**; ví dụ appliance chạy trong **data center riêng** thì đăng ký IP thủ công.

Rất khó làm thực hành GWLB nên bỏ qua. Quan trọng nhất là **hiểu sơ đồ** – hiểu sơ đồ là hiểu GWLB. Đề thi chỉ hỏi ở mức tổng quan.

---

## 2. Tóm tắt kiến thức

```
Users ──> GWLB ──> [Target group: Firewall / IDS / DPI appliances]
                       │ drop (nếu xấu)
                       └─> trả lại GWLB ──> Application
```

| Đặc điểm | GWLB |
|---|---|
| Tầng | **Layer 3 (IP packets)** |
| Giao thức | **GENEVE, port 6081** |
| Chức năng | Transparent network gateway + load balancer |
| Target | EC2 (instance ID), **Private IP** |
| Use case | **Firewall, IDS/IPS, Deep Packet Inspection**, sửa payload |

### Mẹo thi SAA
- "Inspect toàn bộ traffic bằng appliance bên thứ 3 / firewall ảo" → **GWLB**.
- "**GENEVE / 6081**" → **GWLB**.
- Bảng nhớ nhanh: **ALB = L7 HTTP**, **NLB = L4 TCP/UDP**, **GWLB = L3 IP**.
