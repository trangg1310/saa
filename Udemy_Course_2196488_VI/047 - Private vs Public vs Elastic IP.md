# Bài 047 – Private IP vs Public IP vs Elastic IP

> Khóa học: AWS Certified Solutions Architect – Associate (SAA) · Giảng viên: Stephane Maarek

---

## 1. Bản dịch tiếng Việt

Giờ đến khái niệm **Private IP và Public IP**. Có thể quá cơ bản với một số bạn, nhưng nhiều người cần giúp nên giảng viên giải thích cho tất cả.

### IPv4 và IPv6
- **IPv4**: phổ biến nhất – **4 số cách nhau bởi 3 dấu chấm** (vd. `1.160.10.240`).
- **IPv6**: ít phổ biến hơn, là chuỗi dài gồm số và chữ (vd. `3ffe:1900:4545:3:200:f8ff:fe21:67cf`).
- Khóa học chỉ dùng IPv4, nhưng AWS cũng hỗ trợ IPv6.
- IPv4 vẫn là định dạng phổ biến nhất trên mạng; IPv6 hay dùng cho **IoT**.
- IPv4 cho phép khoảng **3,7 tỷ địa chỉ** trong không gian public và **sắp cạn kiệt**. Mỗi số dao động **0–255**.

### Ví dụ
- Một web server public (vd. EC2 instance) có **public IP**, một server khác cũng có public IP → chúng nói chuyện với nhau qua public IP.
- Một công ty có **mạng riêng (private network)** với **dải IP private**. Mọi máy trong mạng riêng giao tiếp với nhau qua **private IP**. Khi đi qua **internet gateway** (cổng public), các máy cũng truy cập được server bên ngoài.
- Một công ty khác cũng có mạng riêng, các máy giao tiếp nội bộ, và có thể ra internet qua internet gateway.

→ Có **public IP** thì **truy cập được từ internet**; có **private IP** thì **chỉ truy cập được trong mạng riêng**.

### So sánh
**Public IP:**
- Máy có thể được **định danh trên internet (WWW)**.
- Phải **duy nhất trên toàn web** – không hai máy nào có cùng public IP.
- Dễ tra **vị trí địa lý** (geolocation) từ IP.

**Private IP:**
- Máy chỉ được định danh **trong mạng riêng**.
- Chỉ cần **duy nhất trong mạng riêng đó** – hai công ty khác nhau có thể dùng cùng private IP, không vấn đề gì.
- Máy trong mạng riêng ra internet qua **NAT** + **internet gateway** (đóng vai trò proxy).
- Chỉ **một số dải IP nhất định** được dùng làm private IP.

### Elastic IP
Khi **stop rồi start** EC2 instance, **public IP sẽ đổi**. Nếu cần **public IP cố định** → dùng **Elastic IP**.

- Elastic IP là một **public IPv4 bạn sở hữu** chừng nào chưa xóa nó.
- Chỉ gắn được vào **một instance tại một thời điểm**.
- Có thể dùng để **che giấu sự cố** của instance/phần mềm bằng cách **nhanh chóng chuyển** Elastic IP sang instance khác – nhưng đây là mẫu ít gặp.
- Mỗi tài khoản chỉ có **5 Elastic IP** (có thể xin AWS tăng, nhưng hiếm khi cần).

**Khuyến nghị: tránh dùng Elastic IP** – thường phản ánh **quyết định kiến trúc kém**. Thay vào đó:
- Dùng public IP ngẫu nhiên và **gán DNS name** cho nó (**Route 53**) – kiểm soát tốt hơn, dễ mở rộng hơn.
- Hoặc dùng **Load Balancer** và **không dùng public IP** cho instance – mẫu tốt nhất trên AWS.

### Trên EC2
- Mặc định EC2 có **private IP** cho mạng nội bộ AWS và **public IP** cho internet.
- Khi SSH vào EC2, **không dùng được private IP** vì không cùng mạng (trừ khi có **VPN**) – chỉ dùng **public IP**.
- Nếu instance bị stop rồi start, **public IP có thể đổi**.

---

## 2. Phân tích & tóm tắt kiến thức

| | Public IP | Private IP | Elastic IP |
|---|---|---|---|
| Truy cập từ internet | ✅ | ❌ (cần VPN/NAT) | ✅ |
| Tính duy nhất | Toàn internet | Trong mạng riêng | Toàn internet |
| Đổi khi stop/start | **Có** | **Không** | **Không** |
| Giới hạn | — | — | **5 / Region / tài khoản** (soft limit) |
| Chi phí | Có tính phí (từ 2/2024) | Miễn phí | Có tính phí |

### Dải Private IP (RFC 1918)
- `10.0.0.0/8`
- `172.16.0.0/12` (AWS default VPC dùng `172.31.0.0/16`)
- `192.168.0.0/16`

### Mẹo thi SAA
- "Cần IP public cố định khi stop/start" → **Elastic IP**.
- Kiến trúc tốt hơn: **Route 53 DNS** hoặc **Load Balancer** thay vì Elastic IP.
- Elastic IP có thể **chuyển nhanh** sang instance khác để failover (nhưng ít dùng).
